"""Busca señales de página genérica. Uso: python revisa.py <carpeta>
Solo lee archivos. Un aviso no es un error: revisa cada caso."""
import re
import sys
from pathlib import Path

EXT = {".html", ".vue", ".jsx", ".tsx", ".svelte", ".astro", ".php", ".css"}
NO = {"node_modules", ".git", "vendor", "dist", "build", ".next", ".nuxt"}
SEÑALES = [
    ("degradado", re.compile(r"linear-gradient\(|bg-gradient-to-|bg-linear-to-")),
    ("enlace que no lleva a ningún lado", re.compile(r"href=[\"\']#[\"\']")),
    ("título de plantilla", re.compile(r"<title>\s*(Vite|React App|Document|Create Next App)", re.I)),
    ("frase genérica", re.compile(r"siguiente nivel|soluciones innovadoras|impulsado por ia|transforma tu negocio", re.I)),
    ("texto de relleno", re.compile(r"lorem ipsum", re.I)),
    ("emoji como adorno", re.compile(r"[\U0001F680\u26A1\u2728\U0001F512\U0001F4A1\U0001F3AF]")),
]


def revisa(texto):
    return [(i, nombre) for i, linea in enumerate(texto.splitlines(), 1) for nombre, patron in SEÑALES if patron.search(linea)]


def main():
    if len(sys.argv) != 2 or not Path(sys.argv[1]).is_dir():
        sys.exit(__doc__)
    raiz, vistos, total = Path(sys.argv[1]), 0, 0
    for f in sorted(raiz.rglob("*")):
        if f.suffix not in EXT or not f.is_file() or NO & set(f.relative_to(raiz).parts):
            continue
        vistos += 1
        for linea, nombre in revisa(f.read_text(encoding="utf-8", errors="ignore")):
            print(f"- {f.relative_to(raiz)}:{linea}: {nombre}")
            total += 1
    print(f"{vistos} archivos revisados, {total} avisos")


if __name__ == "__main__":
    main()
