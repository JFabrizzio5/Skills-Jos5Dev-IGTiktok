---
name: indices-de-base-de-datos
description: Encuentra consultas lentas y decide qué índice ayuda, sin llenar la base de índices. Úsala cuando digan "la consulta tarda", "mi sistema va más lento con más datos", "qué índice pongo" o "revisa este SQL".
---

# Índices de base de datos

## Pasos

1. Pide la consulta, el motor, las tablas y cuántos renglones tienen.
2. Lee el plan de ejecución antes de opinar.
3. Busca primero si trae datos de más o se repite.
4. Propón un índice y explica qué consulta atiende.
5. Mide antes y después con un volumen parecido al real.

## Cómo responder

Empieza por lo que más afecta. Para cada punto di qué encontraste, dónde, por qué importa y qué cambiarías. Separa lo comprobado de lo que supones, y no cambies archivos sin que te lo pidan.

## Reglas a detalle

Abre solo las que apliquen al caso.

- [Mira el plan antes de crear un índice](reglas/01-mira-el-plan-antes-de-crear-un.md)
- [Indexa lo que buscas](reglas/02-indexa-lo-que-buscas.md)
- [El orden de las columnas importa](reglas/03-el-orden-de-las-columnas-importa.md)
- [No envuelvas la columna en una función](reglas/04-no-envuelvas-la-columna-en-una-funcion.md)
- [Cuidado con el comodín al inicio](reglas/05-cuidado-con-el-comodin-al-inicio.md)
- [Compara con el mismo tipo](reglas/06-compara-con-el-mismo-tipo.md)
- [Cada índice cuesta al escribir](reglas/07-cada-indice-cuesta-al-escribir.md)
- [Quita los repetidos](reglas/08-quita-los-repetidos.md)
- [Pide solo las columnas que ocupas](reglas/09-pide-solo-las-columnas-que-ocupas.md)
- [Pocos valores distintos ayudan poco](reglas/10-pocos-valores-distintos-ayudan-poco.md)
- [Evita saltarte miles de renglones](reglas/11-evita-saltarte-miles-de-renglones.md)
- [Lo único se protege en la base](reglas/12-lo-unico-se-protege-en-la-base.md)
- [Revisa las llaves foráneas](reglas/13-revisa-las-llaves-foraneas.md)
- [Prueba con muchos datos](reglas/14-prueba-con-muchos-datos.md)
- [Créalo sin detener el servicio](reglas/15-crealo-sin-detener-el-servicio.md)
- [Actualiza las estadísticas](reglas/16-actualiza-las-estadisticas.md)
- [Encuentra las consultas repetidas](reglas/17-encuentra-las-consultas-repetidas.md)
- [Activa el registro de lentas](reglas/18-activa-el-registro-de-lentas.md)
- [Mide antes y después](reglas/19-mide-antes-y-despues.md)
- [Deja escrito para qué es](reglas/20-deja-escrito-para-que-es.md)
