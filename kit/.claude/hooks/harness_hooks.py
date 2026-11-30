"""Hooks do harness de escrita acadêmica.

Uso (configurado em .claude/settings.json):
    python -X utf8 harness_hooks.py edicao   # PreToolUse  Edit|Write|MultiEdit
    python -X utf8 harness_hooks.py leitura  # PreToolUse  Read|Grep|Glob
    python -X utf8 harness_hooks.py comando  # PreToolUse  Bash|PowerShell
    python -X utf8 harness_hooks.py marca    # PostToolUse Edit|Write|MultiEdit
    python -X utf8 harness_hooks.py parada   # Stop

Lê o evento em JSON pela entrada padrão e responde em JSON pela saída padrão.
As regras vêm de harness/perfil.json e de harness/regras_texto.py, na raiz do projeto.
"""
import json
import os
import re
import shutil
import sys
import time
from pathlib import Path


def ler_evento():
    bruto = sys.stdin.buffer.read().decode("utf-8", "replace")
    return json.loads(bruto) if bruto.strip() else {}


def raiz_projeto(evento):
    return Path(os.environ.get("CLAUDE_PROJECT_DIR") or evento.get("cwd") or ".").resolve()


def responder_pre(decisao, motivo):
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "PreToolUse",
        "permissionDecision": decisao,
        "permissionDecisionReason": motivo}}, ensure_ascii=False))
    sys.exit(0)


def relativo(raiz, caminho):
    try:
        return Path(caminho).resolve().relative_to(raiz).as_posix()
    except (ValueError, OSError):
        return None


def textos_novos(nome, entrada):
    if nome == "Write":
        return [entrada.get("content", "")]
    if nome == "Edit":
        return [entrada.get("new_string", "")]
    if nome == "MultiEdit":
        return [e.get("new_string", "") for e in entrada.get("edits", [])]
    return []


SAIDA = Path("harness") / "saida"
EXTENSOES_TEXTO = (".tex", ".bib", ".sty", ".cls", ".md", ".txt")


# === Cópia de segurança da rodada (base do DE/PARA e do desfazer) ===

def guardar_base(raiz, rel):
    """Antes da primeira edição de um arquivo na rodada, guarda a versão atual."""
    if not rel or rel.startswith("harness/") or rel.startswith(".claude/") or not rel.endswith(EXTENSOES_TEXTO):
        return
    pasta = raiz / SAIDA / "rodada"
    destino = pasta / "base" / rel
    origem = raiz / rel
    if destino.exists():
        return
    try:
        if origem.exists():
            destino.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(origem, destino)
        else:
            pasta.mkdir(parents=True, exist_ok=True)
            novos = pasta / "novos.txt"
            atuais = novos.read_text(encoding="utf-8").splitlines() if novos.exists() else []
            if rel not in atuais:
                novos.write_text("\n".join(atuais + [rel]) + "\n", encoding="utf-8")
    except OSError:
        pass


# === Aprovação em lote ===

def lote_aprovado(raiz):
    p = raiz / SAIDA / "aprovacao.json"
    try:
        d = json.loads(p.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return []
    validade = d.get("validade_min", 120) * 60
    if time.time() - p.stat().st_mtime > validade:
        return []
    return d.get("itens", [])


def edicao_no_lote(raiz, rel, novos):
    itens = [i for i in lote_aprovado(raiz) if i.get("arquivo") == rel]
    if not itens:
        return False
    def norm(t):
        return re.sub(r"\s+", " ", t).strip()
    paras = [norm(i.get("para", "")) for i in itens]
    preenchidos = [n for n in novos if n.strip()]
    if not preenchidos:
        # apagar texto só passa sem confirmação se o lote aprovou exatamente uma remoção nesse arquivo
        return any(p == "" for p in paras)
    return all(any(norm(n) in p for p in paras) for n in preenchidos)


def resumo_lote(conteudo):
    try:
        itens = json.loads(conteudo).get("itens", [])
    except ValueError:
        return "arquivo de aprovação inválido"
    linhas = [f"{i + 1}. {it.get('arquivo', '?')}: {re.sub(chr(10), ' ', it.get('para', ''))[:80]}" for i, it in enumerate(itens[:12])]
    extra = f" (+{len(itens) - 12})" if len(itens) > 12 else ""
    return f"Aprovar o lote de {len(itens)} mudança(s) DE/PARA{extra}: " + " | ".join(linhas)


# === Edição de arquivos ===

def checar_edicao(evento, raiz, perfil, rt):
    nome = evento.get("tool_name", "")
    entrada = evento.get("tool_input", {})
    arquivo = entrada.get("file_path", "")
    if not arquivo:
        sys.exit(0)

    bloqueadas = rt.resolver(raiz, perfil.get("somente_leitura", []) + perfil.get("dados_sensiveis", []))
    if bloqueadas and rt.dentro_de(arquivo, bloqueadas):
        responder_pre("deny", f"{arquivo} está em pasta somente leitura ou de dados sensíveis do perfil do harness.")

    rel = relativo(raiz, arquivo) or ""
    novos = textos_novos(nome, entrada)

    if rel == (SAIDA / "aprovacao.json").as_posix():
        responder_pre("ask", resumo_lote("\n".join(novos)))

    guardar_base(raiz, rel)
    if not rel.endswith(".tex"):
        sys.exit(0)

    chaves = rt.chaves_bibliografia(raiz, perfil)
    bloqueios, alertas = rt.analisar_texto("\n".join(novos), rel, perfil, chaves or None)
    if bloqueios:
        responder_pre("deny", "Guardrail de texto: " + "; ".join(bloqueios) + ".")
    if alertas:
        responder_pre("ask", "Revisar antes de aplicar: " + "; ".join(alertas) + ".")
    if perfil.get("confirmar_edicao_tex", True):
        if edicao_no_lote(raiz, rel, novos):
            sys.exit(0)
        responder_pre("ask", f"Edição em {rel}: confirme que o DE/PARA foi aprovado.")
    sys.exit(0)


# === Leitura de dados sensíveis ===

def checar_leitura(evento, raiz, perfil, rt):
    entrada = evento.get("tool_input", {})
    sensiveis = rt.resolver(raiz, perfil.get("dados_sensiveis", []))
    if not sensiveis:
        sys.exit(0)
    for chave in ("file_path", "path", "pattern"):
        valor = entrada.get(chave)
        if valor and (rt.dentro_de(valor if Path(valor).is_absolute() else raiz / valor, sensiveis)):
            responder_pre("deny", "Leitura bloqueada: a pasta contém dados sensíveis (dados_sensiveis no perfil). "
                                  "Só dados anonimizados podem ser lidos pelo Claude (EVI-14).")
    # busca ou listagem recursiva a partir de uma pasta que contém dados sensíveis
    if evento.get("tool_name") in ("Grep", "Glob"):
        caminho = entrada.get("path") or str(raiz)
        base = Path(caminho) if Path(caminho).is_absolute() else raiz / caminho
        if any(rt.dentro_de(s, [base]) for s in sensiveis):
            responder_pre("ask", f"A busca em '{caminho}' pode alcançar a pasta de dados sensíveis (EVI-14). "
                                 "Confirme só se o .gitignore exclui essa pasta ou restrinja a busca a outra pasta.")
    sys.exit(0)


# === Comandos de terminal ===

def checar_comando(evento, raiz, perfil, rt):
    cmd = evento.get("tool_input", {}).get("command", "")
    if not cmd:
        sys.exit(0)

    for expr in perfil.get("comandos_proibidos", []):
        if re.search(expr, cmd):
            responder_pre("deny", f"Comando proibido pelo perfil do harness: /{expr}/.")

    sensiveis = rt.resolver(raiz, perfil.get("dados_sensiveis", []))
    if sensiveis and rt.citado_em_comando(cmd, sensiveis):
        responder_pre("deny", "O comando menciona uma pasta de dados sensíveis (EVI-14). "
                              "A anonimização é feita pelo usuário, fora da sessão do Claude.")

    escrita = r"(\brm\b|\bmv\b|\bcp\b|>|\bsed\s+-i|Remove-Item|Move-Item|Set-Content|Out-File|git\s+(commit|push|reset|checkout|switch|merge|rebase|stash|clean))"
    ro = rt.resolver(raiz, perfil.get("somente_leitura", []))
    if ro and rt.citado_em_comando(cmd, ro) and re.search(escrita, cmd):
        responder_pre("deny", "O comando parece escrever numa pasta somente leitura do perfil.")

    if re.search(r"git\s+commit", cmd):
        if re.search(r"Co-Authored-By|Claude-Session|Generated with \[?Claude", cmd, re.I):
            responder_pre("deny", "Mensagem de commit com atribuição ao Claude. Remova essas linhas.")
        responder_pre("ask", "Commit: confirme que o autor aprovou a mensagem e o conteúdo.")
    if re.search(r"git\s+push", cmd):
        if re.search(r"\s(-f|--force|--force-with-lease)\b", cmd):
            responder_pre("deny", "Push forçado não é permitido pelo harness.")
        responder_pre("ask", "Push: confirme que o autor pediu o envio desta branch, separado do commit.")
    if re.search(r"git\s+(reset\s+--hard|clean\s+-[a-z]*f|checkout\s+--\s|restore\s)", cmd):
        responder_pre("ask", "Comando do Git que descarta mudanças: confirme com o autor.")
    sys.exit(0)


# === Estado do loop de diagramação ===

def ler_estado(raiz):
    try:
        return json.loads((raiz / SAIDA / "estado.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def gravar_estado(raiz, estado):
    p = raiz / SAIDA / "estado.json"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(estado, ensure_ascii=False, indent=2), encoding="utf-8")


def marcar(evento, raiz, perfil, rt):
    arquivo = evento.get("tool_input", {}).get("file_path", "")
    rel = relativo(raiz, arquivo) or ""
    gatilhos = tuple(perfil.get("extensoes_que_exigem_verificacao", [".tex", ".bib", ".png", ".pdf", ".jpg"]))
    if rel.endswith(gatilhos) and not rel.startswith("harness/"):
        estado = ler_estado(raiz)
        estado["alterado_em"] = time.time()
        estado.setdefault("arquivos_alterados", [])
        if rel not in estado["arquivos_alterados"]:
            estado["arquivos_alterados"].append(rel)
        gravar_estado(raiz, estado)
    sys.exit(0)


def parada(evento, raiz, perfil, rt):
    if evento.get("stop_hook_active"):
        sys.exit(0)
    estado = ler_estado(raiz)
    if estado.get("alterado_em", 0) > estado.get("verificado_em", 0):
        arqs = ", ".join(estado.get("arquivos_alterados", [])[:8])
        print(json.dumps({"decision": "block", "reason": (
            "Loop de diagramação pendente: houve edição em " + arqs +
            " depois da última verificação. Rode `python -X utf8 harness/verificar_diagramacao.py`, "
            "inspecione as páginas apontadas, gere o DE/PARA com `python -X utf8 harness/rodada.py de-para` "
            "e relate o resultado ao autor antes de encerrar.")}, ensure_ascii=False))
    sys.exit(0)


def main():
    modo = sys.argv[1] if len(sys.argv) > 1 else ""
    evento = ler_evento()
    raiz = raiz_projeto(evento)
    sys.path.insert(0, str(raiz / "harness"))
    try:
        import regras_texto as rt
    except ImportError:
        sys.exit(0)
    perfil = rt.carregar_perfil(raiz)
    {"edicao": checar_edicao, "leitura": checar_leitura, "comando": checar_comando,
     "marca": marcar, "parada": parada}.get(modo, lambda *a: sys.exit(0))(evento, raiz, perfil, rt)


if __name__ == "__main__":
    main()
