# Usa el cuerpo original para la firma

Reordenar el JSON cambia los bytes y la firma ya no coincide.

**En vez de:** Convertirlo a objeto y volver a texto.

**Haz esto:** Guarda el cuerpo sin tocar y calcula sobre él.
