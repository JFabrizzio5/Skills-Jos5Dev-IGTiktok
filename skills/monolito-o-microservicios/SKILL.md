---
name: monolito-o-microservicios
description: Ayuda a decidir entre monolito modular y microservicios según equipo, carga y negocio. Úsala cuando digan "¿uso microservicios?", "cómo divido mi sistema", "mi monolito ya no aguanta" o "revisa mi arquitectura".
---

# Monolito o microservicios

## Pasos

1. Pregunta cuántos usuarios hay, cuántas personas lo mantienen y qué duele hoy.
2. Ubica las áreas del negocio y qué datos usa cada una.
3. Propón primero la opción más simple que resuelva el problema.
4. Di qué se gana, qué se pierde y qué señal haría cambiar de idea.
5. Si hay que separar, saca una sola pieza y mide.

## Cómo responder

Empieza por lo que más afecta. Para cada punto di qué encontraste, dónde, por qué importa y qué cambiarías. Separa lo comprobado de lo que supones, y no cambies archivos sin que te lo pidan.

## Reglas a detalle

Abre solo las que apliquen al caso.

- [Empieza con un monolito modular](reglas/01-empieza-con-un-monolito-modular.md)
- [Separa por área del negocio](reglas/02-separa-por-area-del-negocio.md)
- [Que un módulo no toque las tablas de otro](reglas/03-que-un-modulo-no-toque-las-tablas.md)
- [Separa cuando algo crece distinto](reglas/04-separa-cuando-algo-crece-distinto.md)
- [Revisa si tu equipo puede operarlo](reglas/05-revisa-si-tu-equipo-puede-operarlo.md)
- [Una llamada por red puede fallar](reglas/06-una-llamada-por-red-puede-fallar.md)
- [Cada servicio es dueño de sus datos](reglas/07-cada-servicio-es-dueno-de-sus-datos.md)
- [Ya no hay una sola transacción](reglas/08-ya-no-hay-una-sola-transaccion.md)
- [Guarda el evento junto con el cambio](reglas/09-guarda-el-evento-junto-con-el-cambio.md)
- [Cuidado con el monolito repartido](reglas/10-cuidado-con-el-monolito-repartido.md)
- [Evita cadenas largas de llamadas](reglas/11-evita-cadenas-largas-de-llamadas.md)
- [Dale un identificador a cada petición](reglas/12-dale-un-identificador-a-cada-peticion.md)
- [Cambia los contratos sin romper](reglas/13-cambia-los-contratos-sin-romper.md)
- [Automatiza antes de dividir](reglas/14-automatiza-antes-de-dividir.md)
- [Saca una pieza a la vez](reglas/15-saca-una-pieza-a-la-vez.md)
- [Que una falla no tire a las demás](reglas/16-que-una-falla-no-tire-a-las.md)
- [No separes por tecnología](reglas/17-no-separes-por-tecnologia.md)
- [Calcula el costo completo](reglas/18-calcula-el-costo-completo.md)
- [Escribe la señal que te haría separar](reglas/19-escribe-la-senal-que-te-haria-separar.md)
- [También se vale volver a juntar](reglas/20-tambien-se-vale-volver-a-juntar.md)
