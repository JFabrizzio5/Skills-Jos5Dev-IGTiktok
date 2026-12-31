"""Revisa Dockerfile y Compose por texto. Uso: python revisa.py <carpeta>
Solo lee archivos. Es una ayuda: confirma cada aviso antes de cambiar algo."""
import re
import sys
from pathlib import Path

NO = {"node_modules", ".git", "vendor", "dist", "build"}


def dockerfile(texto):
    avisos = []
    etapas = set()
    for imagen, etapa in re.findall(r"(?im)^FROM\s+(?:--\S+\s+)*(\S+)(?:\s+AS\s+(\S+))?", texto):
        ultima = imagen.rsplit("/", 1)[-1]
        if imagen.lower() not in etapas and imagen != "scratch" and "$" not in imagen and "@" not in imagen:
            if ":" not in ultima or ultima.endswith(":latest"):
                avisos.append(f"imagen sin versión fija: {imagen}")
        if etapa:
            etapas.add(etapa.lower())
    if not re.search(r"(?im)^USER\s+", texto):
        avisos.append("no define USER: puede correr como root")
    if re.search(r"(?im)^(ENV|ARG)\s+\w*(PASSWORD|SECRET|TOKEN|API_KEY)\w*[= ]\s*\S+", texto):
        avisos.append("parece tener un secreto en ENV o ARG")
    todo = re.search(r"(?im)^COPY\s+\.\s+\S+", texto)
    instala = re.search(r"(?im)^RUN\s+.*(npm (ci|install)|pip install|composer install)", texto)
    if todo and instala and todo.start() < instala.start():
        avisos.append("copia todo antes de instalar dependencias: aprovecha menos la caché")
    return avisos


def compose(texto):
    avisos = []
    for puerto in re.findall(r"(?m)^\s*-\s*[\"\']?(\d+:(?:6379|5432|3306|27017|1433))\b", texto):
        avisos.append(f"publica el puerto de una base de datos en todas las interfaces: {puerto}")
    return avisos


def main():
    if len(sys.argv) != 2 or not Path(sys.argv[1]).is_dir():
        sys.exit(__doc__)
    raiz, vistos, total = Path(sys.argv[1]), 0, 0
    for f in sorted(raiz.rglob("*")):
        if not f.is_file() or NO & set(f.relative_to(raiz).parts):
            continue
        es_docker = f.name.startswith("Dockerfile")
        es_compose = re.fullmatch(r"(docker-)?compose[\w.-]*\.ya?ml", f.name)
        if not es_docker and not es_compose:
            continue
        vistos += 1
        avisos = (dockerfile if es_docker else compose)(f.read_text(encoding="utf-8", errors="ignore"))
        if es_docker and not (f.parent / ".dockerignore").exists() and not (raiz / ".dockerignore").exists():
            avisos.append("falta .dockerignore")
        for a in avisos:
            print(f"- {f.relative_to(raiz)}: {a}")
        total += len(avisos)
    print(f"{vistos} archivos revisados, {total} avisos")


if __name__ == "__main__":
    main()
