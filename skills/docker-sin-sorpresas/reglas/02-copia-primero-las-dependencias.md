# Copia primero las dependencias

Así Docker reutiliza esa capa si solo cambió tu código.

**En vez de:** `COPY . .` antes de instalar.

**Haz esto:** Copia el archivo de dependencias, instala y después copia el resto.
