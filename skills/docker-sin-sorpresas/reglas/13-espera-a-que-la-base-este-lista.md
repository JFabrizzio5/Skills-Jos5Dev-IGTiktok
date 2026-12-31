# Espera a que la base esté lista

`depends_on` a secas solo espera a que arranque.

**En vez de:** Suponer que ya acepta conexiones.

**Haz esto:** Combínalo con `condition: service_healthy` y reintentos en la app.
