"""Gera data.js do app Club Pan a Tu Ritmo a partir dos e-books (nossos).
Base: 30 panes (PAN 1.0). Fila diaria: recetas de Cocina Ligera + Sopas + Guia.
Uso: python3 -I build_data.py
"""
import json, re, pathlib

MIDIA = pathlib.Path("/Users/luizgabriel/Documents/Agency-Machine-Midia/02-Projetos/Luiz100x")
BASE = MIDIA / "P.OF-Pan-A-Tu-Ritmo/ebook/ebook.md"
FILA = [MIDIA / "P.OF-Pan-Sin-Gluten/producto" / p / "ebook.md" for p in ("cocina-ligera", "sopas", "guia-ligera")]
OUT = pathlib.Path(__file__).with_name("data.js")


def recetas(md_path):
    txt = md_path.read_text(encoding="utf-8")
    out, grupo = [], ""
    partes = re.split(r"^(#{2,3} .*)$", txt, flags=re.M)
    for i in range(1, len(partes), 2):
        tit, corpo = partes[i], partes[i + 1]
        if tit.startswith("## "):
            grupo = re.sub(r"^## (Grupo \d+\. )?", "", tit).strip()
            continue
        m = re.match(r"^### (\d+)\. (.+)$", tit)
        if not m or "**Ingredientes**" not in corpo:
            continue
        def bloco(nome):
            b = re.search(rf"\*\*{nome}\*\*\s*\n(.*?)(?=\n\*\*|\n\||\Z)", corpo, flags=re.S)
            return [re.sub(r"^(- |\d+\. )", "", l).strip() for l in b.group(1).strip().splitlines() if l.strip()] if b else []
        info = dict(re.findall(r"\*\*(Rendimiento|Tiempo):\*\*\s*(.+?)\s*$", corpo, flags=re.M))
        consejo = re.search(r"\*\*Consejo:\*\*\s*(.+)", corpo)
        kcal = re.search(r"\|\s*[^|]*\|\s*(\d+)\s*\|", corpo.split("| Porción")[-1]) if "| Porción" in corpo else None
        out.append({
            "t": m.group(2).strip(), "g": grupo,
            "tiempo": info.get("Tiempo", ""), "rinde": info.get("Rendimiento", ""),
            "ing": bloco("Ingredientes"), "pasos": bloco("Preparación"),
            "tip": consejo.group(1).strip() if consejo else "",
            "kcal": int(kcal.group(1)) if kcal else None,
        })
    return out


base = recetas(BASE)
fila = [r for p in FILA if p.exists() for r in recetas(p)]
OUT.write_text("window.BASE=" + json.dumps(base, ensure_ascii=False) + ";\nwindow.FILA=" + json.dumps(fila, ensure_ascii=False) + ";\n", encoding="utf-8")
print(f"base={len(base)} fila={len(fila)} -> {OUT}")
