# Decide qué pasa si se cae

Por defecto, el contenedor no vuelve a levantarse.

**En vez de:** Descubrirlo después de reiniciar el servidor.

**Haz esto:** Usa `restart: unless-stopped` si es un servicio.
