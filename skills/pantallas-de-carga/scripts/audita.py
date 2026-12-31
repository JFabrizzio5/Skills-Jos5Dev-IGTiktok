"""Busca pantallas de carga en un proyecto web. Uso: python audita.py <carpeta>
Solo lee archivos; no cambia nada. Es búsqueda por texto: confirma cada caso leyendo el archivo."""
import re, sys
from pathlib import Path
EXT = {'.vue', '.jsx', '.tsx', '.js', '.ts', '.svelte', '.html', '.php', '.astro'}
NO = {'node_modules', 'dist', 'build', '.git', 'vendor', '.next', '.nuxt', 'coverage', 'public'}
SPIN = re.compile(r'spinner|animate-spin|fa-spin|\bloader\b|CircularProgress|v-progress-circular', re.I)
TXT = re.compile(r'>\s*(cargando|loading|espere|por favor espera)[^<]{0,30}<|["\'](cargando|loading)\.{2,3}["\']', re.I)
SKEL = re.compile(r'skeleton|animate-pulse', re.I)
PIDE = re.compile(r'\bfetch\(|axios\b[.(]|useQuery\(|useSWR\(|\$http\.')
ESTADO = re.compile(r'isLoading|loading|cargando|pending|isFetching|busy', re.I)
FALLA = re.compile(r'\bcatch\b|onError|isError|\.error\b|error\.value', re.I)


def main():
    if len(sys.argv) < 2 or not Path(sys.argv[1]).is_dir():
        sys.exit(__doc__)
    raiz = Path(sys.argv[1]); spin, txt, sin_carga, sin_error, con_skel, n = [], [], [], [], 0, 0
    for f in sorted(raiz.rglob('*')):
        if f.suffix not in EXT or not f.is_file() or NO & set(f.relative_to(raiz).parts) or f.name.endswith('.min.js') or f.stat().st_size > 800_000:
            continue
        s = f.read_text(encoding='utf-8', errors='ignore'); r = f.relative_to(raiz); n += 1; con_skel += bool(SKEL.search(s))
        for i, linea in enumerate(s.splitlines(), 1):
            if SPIN.search(linea): spin.append(f'{r}:{i}  {linea.strip()[:90]}')
            elif TXT.search(linea): txt.append(f'{r}:{i}  {linea.strip()[:90]}')
        if PIDE.search(s):
            if not ESTADO.search(s): sin_carga.append(str(r))
            if not FALLA.search(s): sin_error.append(str(r))
    print(f'{n} archivos revisados; {con_skel} ya usan skeleton\n')
    for t, l in (('Spinners', spin), ('Textos de «Cargando…»', txt), ('Piden datos y no avisan que están cargando', sin_carga), ('Piden datos y no manejan el error', sin_error)):
        print(f'## {t}: {len(l)}'); print('\n'.join('- ' + x for x in l[:40]) + (f'\n- … y {len(l) - 40} más' if len(l) > 40 else '') + '\n' if l else '')


if __name__ == '__main__':
    main()
