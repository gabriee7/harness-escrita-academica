"""Bateria de testes do harness. Roda em Windows, macOS e Linux.

Uso, a partir da raiz do repositório do harness:
    python -X utf8 testes/testar.py              # testes rápidos (sem compilar LaTeX)
    python -X utf8 testes/testar.py --compilar   # também compila os modelos pelo loop

Cria pastas temporárias, instala o kit com o instalador do sistema e confere hooks,
rodada, evidências, perfis de área, revisão das fontes e, com --compilar, os modelos.
Código de saída 0 quando tudo passa.
"""
import json
import os
import platform
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
WINDOWS = platform.system() == "Windows"
BS = chr(92)
resultados = []


def confere(nome, condicao, detalhe=""):
    resultados.append((nome, bool(condicao), detalhe))
    print(f"[{'ok' if condicao else 'FALHOU'}] {nome}{(' : ' + detalhe) if detalhe and not condicao else ''}")


def rodar(cmd, cwd=None, entrada=None, env=None, timeout=900):
    r = subprocess.run(cmd, cwd=cwd, input=entrada, capture_output=True, timeout=timeout,
                       env={**os.environ, **(env or {})})
    return r.returncode, r.stdout.decode("utf-8", "replace") + r.stderr.decode("utf-8", "replace")


def instalar(pasta, modelo):
    if WINDOWS:
        cmd = ["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File",
               str(RAIZ / "ferramentas" / "instalar.ps1"), "-Projeto", str(pasta), "-Modelo", modelo]
    else:
        cmd = ["sh", str(RAIZ / "ferramentas" / "instalar.sh"), str(pasta), "--modelo", modelo]
    return rodar(cmd)


def hook(proj, modo, evento):
    codigo, saida = rodar([sys.executable, "-X", "utf8", str(proj / ".claude/hooks/harness_hooks.py"), modo],
                          entrada=json.dumps(evento).encode(), env={"CLAUDE_PROJECT_DIR": str(proj)})
    linhas = [l for l in saida.splitlines() if l.strip().startswith("{")]
    if not linhas:
        return "permitido", ""
    d = json.loads(linhas[-1])
    if "hookSpecificOutput" in d:
        return d["hookSpecificOutput"]["permissionDecision"], d["hookSpecificOutput"]["permissionDecisionReason"]
    return d.get("decision", "?"), d.get("reason", "")


def editar(proj, arquivo, texto):
    return hook(proj, "edicao", {"tool_name": "Edit", "tool_input": {"file_path": str(proj / arquivo), "new_string": texto}})


def perfil(proj, **mudancas):
    p = proj / "harness" / "perfil.json"
    d = json.loads(p.read_text(encoding="utf-8"))
    for k, v in mudancas.items():
        if isinstance(v, dict) and isinstance(d.get(k), dict):
            d[k].update(v)
        else:
            d[k] = v
    p.write_text(json.dumps(d, ensure_ascii=False, indent=2), encoding="utf-8")


def script(proj, nome, *args):
    return rodar([sys.executable, "-X", "utf8", str(proj / "harness" / nome), *args], cwd=proj)


def main():
    compilar = "--compilar" in sys.argv
    base = Path(tempfile.mkdtemp(prefix="harness-teste-"))
    try:
        # === instalação ===
        modelos = ["monografia-article", "monografia-abntex2", "artigo-abntex2", "apresentacao-beamer"]
        for m in modelos:
            codigo, saida = instalar(base / m, m)
            confere(f"instala {m}", codigo == 0 and (base / m / ".claude/settings.json").exists(), saida[-300:])
        codigo, saida = instalar(base / modelos[0], modelos[0])
        confere("instalador recusa sobrescrever", codigo != 0 and "nada foi copiado" in saida.lower(), saida[-200:])

        proj = base / "artigo-abntex2"
        tex = "main.tex"

        # === hooks: estilos desligados por padrão ===
        confere("nota de rodapé permitida por padrão", editar(proj, tex, "x" + BS + "footnote{y}")[0] == "ask")
        confere("travessão permitido por padrão", editar(proj, tex, "a — b")[0] == "ask")
        confere("citação inexistente bloqueada", editar(proj, tex, BS + "cite{nao2099}")[0] == "deny")
        confere("citação existente aceita", editar(proj, tex, BS + "cite{exemplo2024}")[0] == "ask")
        d, motivo = editar(proj, tex, "Vale ressaltar que")
        confere("expressão de texto gerado pede revisão", d == "ask" and "expressão" in motivo, motivo)

        # === estilos ligados ===
        codigo, saida = script(proj, "aplicar_area.py", "--estilo", "ESC-01,ESC-02,ESC-03", "--gravar")
        confere("liga estilos pelo aplicar_area", codigo == 0, saida[-200:])
        confere("ESC-03 ligado bloqueia nota de rodapé", editar(proj, tex, "x" + BS + "footnote{y}")[0] == "deny")
        confere("ESC-01 ligado bloqueia --", editar(proj, tex, "2002--2023")[0] == "deny")
        confere("ESC-02 ligado bloqueia travessão", editar(proj, tex, "a — b")[0] == "deny")
        confere("opção -{}- continua permitida", editar(proj, tex, BS + "texttt{-{}-opcao}")[0] == "ask")
        confere("-- em figuras/ é isento", editar(proj, "figuras/exemplo-fluxo.tex", BS + "draw (a) -- (b);")[0] == "ask")

        # === idioma ===
        perfil(proj, idioma="en")
        confere("filtro em inglês", "delve" in editar(proj, tex, "We delve into it")[1])
        perfil(proj, idioma="pt")

        # === dados sensíveis ===
        (proj / "dados-brutos").mkdir()
        (proj / "dados-brutos" / "entrevista.txt").write_text("nome real", encoding="utf-8")
        perfil(proj, dados_sensiveis=["dados-brutos"])
        d, _ = hook(proj, "leitura", {"tool_name": "Read", "tool_input": {"file_path": str(proj / "dados-brutos/entrevista.txt")}})
        confere("leitura de dado sensível bloqueada", d == "deny")
        d, _ = hook(proj, "comando", {"tool_name": "Bash", "tool_input": {"command": "cat dados-brutos/entrevista.txt"}})
        confere("comando sobre dado sensível bloqueado", d == "deny")
        d, _ = hook(proj, "leitura", {"tool_name": "Read", "tool_input": {"file_path": str(proj / tex)}})
        confere("leitura comum permitida", d == "permitido")

        # === comandos ===
        d, _ = hook(proj, "comando", {"tool_name": "Bash", "tool_input": {"command": "git commit -m \"x\n\nCo-Authored-By: Claude\""}})
        confere("commit com atribuição bloqueado", d == "deny")
        d, _ = hook(proj, "comando", {"tool_name": "Bash", "tool_input": {"command": "git commit -m \"Inclui capítulo\""}})
        confere("commit pede confirmação", d == "ask")
        d, _ = hook(proj, "comando", {"tool_name": "Bash", "tool_input": {"command": "git push --force origin main"}})
        confere("push forçado bloqueado", d == "deny")
        d, _ = hook(proj, "comando", {"tool_name": "Bash", "tool_input": {"command": "git reset --hard HEAD~1"}})
        confere("reset --hard pede confirmação", d == "ask")

        # === aprovação em lote ===
        aprov = proj / "harness/saida/aprovacao.json"
        lote = {"validade_min": 120, "itens": [{"arquivo": tex, "de": "a", "para": "Texto aprovado em lote."}]}
        d, motivo = hook(proj, "edicao", {"tool_name": "Write", "tool_input": {"file_path": str(aprov), "content": json.dumps(lote)}})
        confere("gravar lote pede aprovação com resumo", d == "ask" and "lote" in motivo, motivo)
        aprov.parent.mkdir(parents=True, exist_ok=True)
        aprov.write_text(json.dumps(lote), encoding="utf-8")
        confere("edição do lote não pede confirmação", editar(proj, tex, "Texto aprovado em lote.")[0] == "permitido")
        confere("edição fora do lote pede confirmação", editar(proj, tex, "Outro texto.")[0] == "ask")
        confere("regra de bloqueio vale dentro do lote", editar(proj, tex, "Texto aprovado em lote." + BS + "footnote{x}")[0] == "deny")
        aprov.unlink()

        # === rodada (cópia, DE/PARA, desfazer) ===
        shutil.rmtree(proj / "harness/saida/rodada", ignore_errors=True)
        original = (proj / tex).read_text(encoding="utf-8")
        editar(proj, tex, "qualquer")  # o hook guarda a base antes da primeira edição
        confere("hook guarda a cópia da rodada", (proj / "harness/saida/rodada/base" / tex).exists())
        (proj / tex).write_text(original.replace("<Texto.>", "Texto novo da rodada."), encoding="utf-8")
        codigo, saida = script(proj, "rodada.py", "de-para")
        confere("DE/PARA gerado por script", "Texto novo da rodada." in saida and (proj / "harness/saida/de_para.md").exists(), saida[-300:])
        script(proj, "rodada.py", "desfazer", tex)
        confere("desfazer restaura o arquivo", (proj / tex).read_text(encoding="utf-8") == original)
        script(proj, "rodada.py", "fechar")

        # === parada ===
        hook(proj, "marca", {"tool_name": "Edit", "tool_input": {"file_path": str(proj / tex)}})
        confere("parada bloqueia sem verificação", hook(proj, "parada", {"stop_hook_active": False})[0] == "block")
        confere("parada libera na reentrada", hook(proj, "parada", {"stop_hook_active": True})[0] == "permitido")

        # === evidências ===
        pac = base / "pacote"
        script(proj, "evidencias.py", "criar", str(pac))
        codigo, pasta = script(proj, "evidencias.py", "nova-coleta", str(pac), "Coleta inicial")
        (Path(pasta.strip().splitlines()[-1]) / "saida.json").write_text("{}", encoding="utf-8")
        script(proj, "evidencias.py", "hashes", str(pac))
        confere("pacote de evidências confere", script(proj, "evidencias.py", "conferir", str(pac))[0] == 0)
        (Path(pasta.strip().splitlines()[-1]) / "saida.json").write_text("{\"x\":1}", encoding="utf-8")
        confere("pacote detecta arquivo alterado", script(proj, "evidencias.py", "conferir", str(pac))[0] == 1)

        # === áreas ===
        codigo, saida = script(proj, "aplicar_area.py", "--listar")
        confere("lista 8 áreas", len([l for l in saida.splitlines() if l.strip()]) == 8, saida)
        codigo, saida = script(proj, "aplicar_area.py", "--area", "direito", "--estilo", "ESC-03")
        confere("avisa conflito entre nota de rodapé e Direito", "conflita" in saida, saida[-300:])

        # === revisão das fontes (pega edição feita por script) ===
        (proj / "secao_extra.tex").write_text("Texto com nota" + BS + "footnote{proibida} e " + BS + "cite{inexistente2099}.", encoding="utf-8")
        sys.path.insert(0, str(proj / "harness"))
        import verificar_diagramacao as vd
        falhas, alertas = vd.checar_fontes(json.loads((proj / "harness/perfil.json").read_text(encoding="utf-8")))
        confere("loop pega nota de rodapé proibida em arquivo editado por script", any("footnote" in f for f in falhas), str(falhas))
        confere("loop pega citação inexistente", any("inexistente2099" in f for f in falhas), str(falhas))
        (proj / "secao_extra.tex").unlink()

        # === compilação dos modelos ===
        if compilar:
            for m in modelos:
                codigo, saida = script(base / m, "verificar_diagramacao.py")
                confere(f"modelo {m} sem falhas no loop", codigo == 0, saida[-500:])
    finally:
        shutil.rmtree(base, ignore_errors=True)

    falhas = [r for r in resultados if not r[1]]
    print(f"\n{len(resultados) - len(falhas)} de {len(resultados)} testes passaram.")
    sys.exit(1 if falhas else 0)


if __name__ == "__main__":
    main()
