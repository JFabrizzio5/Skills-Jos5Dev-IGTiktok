"""Comprueba que cada skill tenga nombre, descripción, pasos y enlaces que existan."""
import re
import sys
from pathlib import Path

raiz = Path(__file__).resolve().parent.parent
fallas, reglas = [], 0
for skill in sorted((raiz / "skills").glob("*/SKILL.md")):
    texto = skill.read_text(encoding="utf-8")
    carpeta = skill.parent
    cabeza = re.match(r"---\nname: (\S+)\ndescription: (.+)\n---\n", texto)
    if not cabeza:
        fallas.append(f"{carpeta.name}: encabezado incompleto")
        continue
    if cabeza[1] != carpeta.name:
        fallas.append(f"{carpeta.name}: el nombre no coincide con la carpeta")
    if len(cabeza[2]) > 1024:
        fallas.append(f"{carpeta.name}: descripción demasiado larga")
    if "## Pasos" not in texto:
        fallas.append(f"{carpeta.name}: faltan los pasos")
    enlazadas = set(re.findall(r"\]\((reglas/[^)]+)\)", texto))
    existentes = {f"reglas/{p.name}" for p in (carpeta / "reglas").glob("*.md")}
    if enlazadas != existentes:
        fallas.append(f"{carpeta.name}: enlaces y archivos no coinciden: {sorted(enlazadas ^ existentes)}")
    for p in (carpeta / "reglas").glob("*.md"):
        reglas += 1
        if "**En vez de:**" not in p.read_text(encoding="utf-8") or "**Haz esto:**" not in p.read_text(encoding="utf-8"):
            fallas.append(f"{carpeta.name}/{p.name}: incompleta")
print("\n".join(fallas) or f"Todo bien: {reglas} reglas")
sys.exit(bool(fallas))
