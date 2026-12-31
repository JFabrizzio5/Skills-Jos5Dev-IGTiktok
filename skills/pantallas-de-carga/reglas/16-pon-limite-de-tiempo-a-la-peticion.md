# Pon límite de tiempo a la petición

Sin límite, la pantalla puede esperar para siempre.

**En vez de:** Un `fetch` sin forma de cancelarse.

**Haz esto:** Usa `AbortController` y muestra el error al vencer el tiempo.
