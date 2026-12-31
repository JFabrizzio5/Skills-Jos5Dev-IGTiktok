# No envuelvas la columna en una función

Puede impedir que se use el índice.

**En vez de:** `WHERE YEAR(fecha) = 2026`.

**Haz esto:** `fecha >= '2026-01-01' AND fecha < '2027-01-01'`.
