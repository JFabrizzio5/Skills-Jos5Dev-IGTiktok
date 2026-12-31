# Dentro del contenedor, localhost es él mismo

Por eso tu API no encuentra la base de datos.

**En vez de:** Conectarse a `localhost:5432`.

**Haz esto:** En Compose, usa el nombre del servicio como host.
