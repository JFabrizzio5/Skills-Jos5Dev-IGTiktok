---
name: webhooks-que-no-fallan
description: Diseña o revisa la recepción de webhooks: firma, repetidos, desorden, reintentos y conciliación. Úsala cuando digan "ya pagaron y el sistema no se enteró", "me llegó doble", "recibir avisos de pagos" o "mi webhook falla".
---

# Webhooks que no fallan

## Pasos

1. Lee la documentación del proveedor: firma, reintentos y tiempos.
2. Sigue un aviso desde que llega hasta su efecto final.
3. Revisa primero firma y repetidos: ahí se pierde dinero.
4. Prueba el mismo evento dos veces, tarde y en desorden.
5. Deja una alerta y una conciliación.

## Cómo responder

Empieza por lo que más afecta. Para cada punto di qué encontraste, dónde, por qué importa y qué cambiarías. Separa lo comprobado de lo que supones, y no cambies archivos sin que te lo pidan.

## Reglas a detalle

Abre solo las que apliquen al caso.

- [Responde rápido y trabaja después](reglas/01-responde-rapido-y-trabaja-despues.md)
- [Verifica la firma](reglas/02-verifica-la-firma.md)
- [Usa el cuerpo original para la firma](reglas/03-usa-el-cuerpo-original-para-la-firma.md)
- [Compara la firma en tiempo constante](reglas/04-compara-la-firma-en-tiempo-constante.md)
- [El mismo aviso puede llegar dos veces](reglas/05-el-mismo-aviso-puede-llegar-dos-veces.md)
- [No confíes en el orden](reglas/06-no-confies-en-el-orden.md)
- [Confirma lo importante con el proveedor](reglas/07-confirma-lo-importante-con-el-proveedor.md)
- [Compara monto y moneda](reglas/08-compara-monto-y-moneda.md)
- [Guarda el aviso original](reglas/09-guarda-el-aviso-original.md)
- [Ten forma de volver a procesar](reglas/10-ten-forma-de-volver-a-procesar.md)
- [Reintenta con pausas crecientes](reglas/11-reintenta-con-pausas-crecientes.md)
- [Aparta los que nunca pasan](reglas/12-aparta-los-que-nunca-pasan.md)
- [Revisa si dejaron de llegar](reglas/13-revisa-si-dejaron-de-llegar.md)
- [Haz una conciliación](reglas/14-haz-una-conciliacion.md)
- [Contesta el código correcto](reglas/15-contesta-el-codigo-correcto.md)
- [Usa HTTPS](reglas/16-usa-https.md)
- [Un secreto por ambiente](reglas/17-un-secreto-por-ambiente.md)
- [Cambia el secreto sin cortar el servicio](reglas/18-cambia-el-secreto-sin-cortar-el-servicio.md)
- [Ignora con calma lo que no conoces](reglas/19-ignora-con-calma-lo-que-no-conoces.md)
- [Prueba repetidos, tarde y en desorden](reglas/20-prueba-repetidos-tarde-y-en-desorden.md)
