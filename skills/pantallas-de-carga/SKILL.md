---
name: pantallas-de-carga
description: Revisa las pantallas de carga de una app o sitio y cambia los spinners por lo que toca en cada caso (skeleton, spinner, barra de progreso o nada). Úsala cuando digan "revisa mis pantallas de carga", "mi app parece trabada", "cambia los spinners", "pon skeletons", al hacer una pantalla nueva que espera datos, o cuando un usuario se queje de que la app tarda o no responde.
---

# Pantallas de carga: que tu app avise

Si ves al taquero preparando tus tacos, esperas. Si nadie te dice nada, te vas. Tu app es igual: la espera dura lo mismo, pero la gente
aguanta más cuando sabe qué está esperando.

## Qué va en cada caso

| Qué está esperando la persona | Qué poner |
|---|---|
| Menos de 1 segundo | **Nada.** Un parpadeo se siente como error |
| Una página, lista o tarjeta que ya sabes cómo se ve | **Skeleton** con la misma forma y tamaño del contenido real |
| Un botón, un reporte o algo chico de 1 a 10 segundos | **Spinner** dentro de ese elemento, no tapando toda la pantalla |
| Más de 10 segundos | **Barra de progreso** con porcentaje o pasos reales, y opción de cancelar o seguir en segundo plano |

## Pasos

1. **Busca.** `python scripts/audita.py <carpeta>` lista spinners, textos de «Cargando…» y peticiones sin estado de carga ni de error. Es una búsqueda por texto: confirma cada caso leyendo el archivo.
2. **Mide.** Cuánto tarda de verdad cada petición (pestaña Red, con la red limitada a 4G lenta). La tabla se decide con ese tiempo, no a ojo.
3. **Entrega una lista antes de cambiar nada:** archivo, qué hay hoy, cuánto tarda, qué debería haber y por qué. Empieza por la pantalla que más se usa.
4. **Cambia de una en una**, con los componentes que ya use el proyecto. No agregues una librería si un `div` con CSS alcanza.
5. **Prueba** con red lenta, con error y con la lista vacía.

## Reglas

- El skeleton mide **lo mismo** que el contenido: si la página brinca al cargar, quedó mal.
- Espera unos 300 ms antes de mostrar algo; así lo rápido no parpadea.
- Que solo cargue lo que cambia. El menú y el título no tienen por qué desaparecer.
- Toda carga tiene tres finales: datos, vacío y **error con botón de reintentar**. Un spinner infinito es un error escondido.
- El botón que guarda o cobra se desactiva mientras trabaja, para que no lo piquen dos veces.
- El porcentaje es real. Si no lo sabes, di en qué paso va; no inventes un 99 %.
- Accesible: `aria-busy="true"` en la zona, `role="status"` en el aviso y nada de animación con `prefers-reduced-motion`.

## Skeleton mínimo

```html
<div class="sk" style="width:60%;height:1.2em"></div>
```

```css
.sk { border-radius: 6px; background: #8883; animation: sk 1.2s ease-in-out infinite alternate; }
@keyframes sk { to { opacity: .45 } }
@media (prefers-reduced-motion: reduce) { .sk { animation: none } }
```

## Ojo

Un skeleton no hace más rápida la app. Si algo tarda más de 3 segundos siempre, di también qué lo está haciendo lento: una consulta
sin índice, traer mil registros para enseñar diez o pedir lo mismo en cada pantalla.

## Reglas a detalle

Abre solo las que apliquen al caso.

- [Lo que tarda menos de un segundo no lleva aviso](reglas/01-lo-que-tarda-menos-de-un-segundo.md)
- [Skeleton cuando ya sabes la forma](reglas/02-skeleton-cuando-ya-sabes-la-forma.md)
- [Spinner solo dentro de lo que espera](reglas/03-spinner-solo-dentro-de-lo-que-espera.md)
- [Barra de progreso arriba de diez segundos](reglas/04-barra-de-progreso-arriba-de-diez-segundos.md)
- [El skeleton mide lo mismo que el contenido](reglas/05-el-skeleton-mide-lo-mismo-que-el.md)
- [El porcentaje no se inventa](reglas/06-el-porcentaje-no-se-inventa.md)
- [Toda carga termina en datos, vacío o error](reglas/07-toda-carga-termina-en-datos-vacio-o.md)
- [El error trae botón de reintentar](reglas/08-el-error-trae-boton-de-reintentar.md)
- [La lista vacía no es un error](reglas/09-la-lista-vacia-no-es-un-error.md)
- [Bloquea el botón mientras guarda](reglas/10-bloquea-el-boton-mientras-guarda.md)
- [Conserva lo que ya se veía](reglas/11-conserva-lo-que-ya-se-veia.md)
- [Solo carga lo que cambia](reglas/12-solo-carga-lo-que-cambia.md)
- [Avisa también a lectores de pantalla](reglas/13-avisa-tambien-a-lectores-de-pantalla.md)
- [Respeta a quien pidió menos movimiento](reglas/14-respeta-a-quien-pidio-menos-movimiento.md)
- [Prueba con la red lenta](reglas/15-prueba-con-la-red-lenta.md)
- [Pon límite de tiempo a la petición](reglas/16-pon-limite-de-tiempo-a-la-peticion.md)
- [Cancela lo que ya no se necesita](reglas/17-cancela-lo-que-ya-no-se-necesita.md)
- [Reserva el espacio de las imágenes](reglas/18-reserva-el-espacio-de-las-imagenes.md)
- [El skeleton no arregla la lentitud](reglas/19-el-skeleton-no-arregla-la-lentitud.md)
