"""Aplica um perfil de área e as preferências de estilo ao harness/perfil.json.

Uso, a partir da raiz do projeto:
    python -X utf8 harness/aplicar_area.py --listar
    python -X utf8 harness/aplicar_area.py --area saude                 # só mostra o DE/PARA
    python -X utf8 harness/aplicar_area.py --area saude --gravar
    python -X utf8 harness/aplicar_area.py --estilo ESC-01,ESC-02 --gravar
    python -X utf8 harness/aplicar_area.py --area direito --estilo ESC-05 --gravar

Sem --gravar, nada é alterado: o script mostra o DE/PARA de cada campo do perfil
e as sugestões da área, para o usuário aprovar antes.
"""
import argparse
import copy
import json
import sys
from pathlib import Path

HARNESS = Path(__file__).resolve().parent
PERFIL = HARNESS / "perfil.json"
AREAS = HARNESS / "areas"


def mesclar(base, extra):
    """Mescla dicionários; listas de estilo são somadas sem repetir."""
    for k, v in extra.items():
        if isinstance(v, dict) and isinstance(base.get(k), dict):
            mesclar(base[k], v)
        elif isinstance(v, list) and isinstance(base.get(k), list) and v:
            base[k] = base[k] + [x for x in v if x not in base[k]]
        else:
            base[k] = copy.deepcopy(v)


def achatar(d, prefixo=""):
    saida = {}
    for k, v in d.items():
        chave = f"{prefixo}{k}"
        if isinstance(v, dict) and k not in ("estilos_disponiveis", "expressoes_por_idioma"):
            saida.update(achatar(v, chave + "."))
        else:
            saida[chave] = v
    return saida


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--listar", action="store_true")
    ap.add_argument("--area")
    ap.add_argument("--estilo", help="identificadores separados por vírgula, por exemplo ESC-01,ESC-02")
    ap.add_argument("--gravar", action="store_true")
    a = ap.parse_args()

    if a.listar:
        for p in sorted(AREAS.glob("*.json")):
            d = json.loads(p.read_text(encoding="utf-8"))
            print(f"{d['id']:28} {d['nome']}")
        return

    perfil = json.loads(PERFIL.read_text(encoding="utf-8"))
    novo = copy.deepcopy(perfil)
    sugestoes = {}

    if a.area:
        arq = AREAS / f"{a.area}.json"
        if not arq.exists():
            sys.exit(f"Área inexistente: {a.area}. Use --listar.")
        area = json.loads(arq.read_text(encoding="utf-8"))
        mesclar(novo, area.get("sobrepor", {}))
        novo["area"] = area["id"]
        sugestoes = area.get("sugestoes", {})

    if a.estilo:
        disponiveis = novo.get("estilos_disponiveis", {})
        for ident in [x.strip() for x in a.estilo.split(",") if x.strip()]:
            if ident not in disponiveis:
                sys.exit(f"Estilo inexistente: {ident}. Disponíveis: {', '.join(disponiveis)}")
            mesclar(novo, {k: v for k, v in disponiveis[ident].items() if k != "descricao"})
            novo.setdefault("estilos_ligados", [])
            if ident not in novo["estilos_ligados"]:
                novo["estilos_ligados"].append(ident)
        citacao = (str(novo.get("citacao", "")) + " " + str(novo.get("citacao_sugerida", ""))).lower()
        if "ESC-03" in novo.get("estilos_ligados", []) and "nota" in citacao:
            print("Atenção: ESC-03 (sem nota de rodapé) conflita com citação em nota de rodapé (CIT-07). "
                  "Confirme com o usuário antes de gravar.\n")
        if "ESC-02" in novo.get("estilos_ligados", []) and novo.get("area") in ("historia-filosofia-letras", "arquitetura-artes-design"):
            print("Atenção: ESC-02 (sem travessão) costuma conflitar com a área escolhida. Confirme com o usuário.\n")

    antes, depois = achatar(perfil), achatar(novo)
    mudancas = [(k, antes.get(k), depois.get(k)) for k in sorted(set(antes) | set(depois)) if antes.get(k) != depois.get(k)]
    print("| Campo do perfil | DE | PARA |\n|---|---|---|")
    for k, de, para in mudancas:
        print(f"| `{k}` | {json.dumps(de, ensure_ascii=False)} | {json.dumps(para, ensure_ascii=False)} |")
    if not mudancas:
        print("| (nenhuma mudança) | | |")
    if sugestoes:
        print("\nSugestões da área (não alteram o perfil; servem para as perguntas ao usuário):")
        for k, v in sugestoes.items():
            print(f"- {k}: {', '.join(v) if isinstance(v, list) else v}")

    if a.gravar and mudancas:
        PERFIL.write_text(json.dumps(novo, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
        print("\nPerfil gravado.")
    elif mudancas:
        print("\nNada foi gravado. Rode de novo com --gravar depois da aprovação do usuário.")


if __name__ == "__main__":
    main()
