# No cambies datos sin una copia

Una corrección masiva se equivoca igual de rápido.

**En vez de:** Un `UPDATE` directo en producción.

**Haz esto:** Prueba con `SELECT`, guarda lo anterior y usa una transacción.
