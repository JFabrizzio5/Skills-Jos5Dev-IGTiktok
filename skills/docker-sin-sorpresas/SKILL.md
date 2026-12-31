---
name: docker-sin-sorpresas
description: Revisa un Dockerfile y un Compose para que el proyecto corra igual en otra máquina y no pierda datos ni enseñe secretos. Úsala cuando digan "en mi máquina sí funciona", "revisa mi Docker", "mi contenedor no conecta con la base" o al preparar un despliegue.
---

# Docker sin sorpresas

## Pasos

1. Lee el Dockerfile, el Compose y el `.dockerignore`; corre `python scripts/revisa.py <carpeta>`.
2. Separa lo que rompe o expone datos de lo que solo es mejora.
3. Propón cambios pequeños y explica cada uno.
4. Construye y levanta desde cero en una carpeta nueva.
5. No borres volúmenes ni imágenes sin enseñar antes qué contienen.

## Cómo responder

Empieza por lo que más afecta. Para cada punto di qué encontraste, dónde, por qué importa y qué cambiarías. Separa lo comprobado de lo que supones, y no cambies archivos sin que te lo pidan.

## Reglas a detalle

Abre solo las que apliquen al caso.

- [Fija la versión de la imagen base](reglas/01-fija-la-version-de-la-imagen-base.md)
- [Copia primero las dependencias](reglas/02-copia-primero-las-dependencias.md)
- [Usa un `.dockerignore`](reglas/03-usa-un-dockerignore.md)
- [Los secretos no van en la imagen](reglas/04-los-secretos-no-van-en-la-imagen.md)
- [Separa construir de ejecutar](reglas/05-separa-construir-de-ejecutar.md)
- [No corras como root](reglas/06-no-corras-como-root.md)
- [Los datos van en un volumen](reglas/07-los-datos-van-en-un-volumen.md)
- [Un volumen no es un respaldo](reglas/08-un-volumen-no-es-un-respaldo.md)
- [Dentro del contenedor, localhost es él mismo](reglas/09-dentro-del-contenedor-localhost-es-el-mismo.md)
- [Escucha en todas las interfaces](reglas/10-escucha-en-todas-las-interfaces.md)
- [No publiques puertos de más](reglas/11-no-publiques-puertos-de-mas.md)
- [Agrega una revisión de salud](reglas/12-agrega-una-revision-de-salud.md)
- [Espera a que la base esté lista](reglas/13-espera-a-que-la-base-este-lista.md)
- [Decide qué pasa si se cae](reglas/14-decide-que-pasa-si-se-cae.md)
- [Limita la memoria](reglas/15-limita-la-memoria.md)
- [Controla el tamaño de los registros](reglas/16-controla-el-tamano-de-los-registros.md)
- [Mira los registros antes de reiniciar](reglas/17-mira-los-registros-antes-de-reiniciar.md)
- [Cuidado al limpiar](reglas/18-cuidado-al-limpiar.md)
- [Construye para el procesador correcto](reglas/19-construye-para-el-procesador-correcto.md)
- [Pruébalo desde cero](reglas/20-pruebalo-desde-cero.md)
