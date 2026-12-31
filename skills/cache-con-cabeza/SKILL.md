---
name: cache-con-cabeza
description: Decide qué guardar en caché, por cuánto tiempo y cuándo borrarlo. Úsala cuando digan "mi sistema está lento", "pon Redis", "salen datos viejos", "cómo invalido la caché" o antes de pagar un servidor más grande.
---

# Caché con cabeza

## Pasos

1. Mide qué consulta se repite y cuánto tarda.
2. Revisa si se arregla sin caché.
3. Pregunta qué tan viejo puede ser el dato sin causar problemas.
4. Define llave, caducidad y evento que la borra.
5. Prueba con la caché vacía, llena, vencida y apagada.

## Cómo responder

Empieza por lo que más afecta. Para cada punto di qué encontraste, dónde, por qué importa y qué cambiarías. Separa lo comprobado de lo que supones, y no cambies archivos sin que te lo pidan.

## Reglas a detalle

Abre solo las que apliquen al caso.

- [Guarda lo que se pide a cada rato](reglas/01-guarda-lo-que-se-pide-a-cada.md)
- [Primero arregla la consulta](reglas/02-primero-arregla-la-consulta.md)
- [Decide cuándo se borra desde el inicio](reglas/03-decide-cuando-se-borra-desde-el-inicio.md)
- [Toda llave tiene caducidad](reglas/04-toda-llave-tiene-caducidad.md)
- [El saldo se lee de la fuente](reglas/05-el-saldo-se-lee-de-la-fuente.md)
- [Incluye al usuario en la llave](reglas/06-incluye-al-usuario-en-la-llave.md)
- [Incluye los filtros en la llave](reglas/07-incluye-los-filtros-en-la-llave.md)
- [Agrega versión a la llave](reglas/08-agrega-version-a-la-llave.md)
- [Que no caduquen todas juntas](reglas/09-que-no-caduquen-todas-juntas.md)
- [Que uno solo la vuelva a llenar](reglas/10-que-uno-solo-la-vuelva-a-llenar.md)
- [La app debe vivir sin ella](reglas/11-la-app-debe-vivir-sin-ella.md)
- [No la uses como base de datos](reglas/12-no-la-uses-como-base-de-datos.md)
- [Limita la memoria](reglas/13-limita-la-memoria.md)
- [Mide si de verdad acierta](reglas/14-mide-si-de-verdad-acierta.md)
- [Guarda respuestas, no errores](reglas/15-guarda-respuestas-no-errores.md)
- [Borra después de guardar en la base](reglas/16-borra-despues-de-guardar-en-la-base.md)
- [Aprovecha la del navegador](reglas/17-aprovecha-la-del-navegador.md)
- [Lo privado no va en cachés compartidas](reglas/18-lo-privado-no-va-en-caches-compartidas.md)
- [Protégela con contraseña y red interna](reglas/19-protegela-con-contrasena-y-red-interna.md)
- [Di qué tan viejo es el dato](reglas/20-di-que-tan-viejo-es-el-dato.md)
