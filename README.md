# Skills de Jos5Dev

Las skills de Claude que menciono en mis videos de TikTok, Instagram y YouTube. Son gratis.

Búscame como **@jos5dev**.

## Skills

| Skill | Video |
|---|---|
| [Pantallas de carga](skills/pantallas-de-carga/SKILL.md) | ¿Spinner o skeleton? |
| [Página sin cara de IA](skills/pagina-sin-cara-de-ia/SKILL.md) | 5 trucos para que tu página no se vea hecha con IA |
| [Explica tu código](skills/explica-tu-codigo/SKILL.md) | Tu código funciona… pero no sabes por qué |
| [Docker sin sorpresas](skills/docker-sin-sorpresas/SKILL.md) | ¿Qué es Docker? El tóper del kínder |
| [Caché con cabeza](skills/cache-con-cabeza/SKILL.md) | ¿Qué es la caché? Tacos al pastor |
| [Webhooks que no fallan](skills/webhooks-que-no-fallan/SKILL.md) | ¿Qué es un webhook? La tortillería |
| [Primer empleo como programador](skills/primer-empleo-programador/SKILL.md) | Tu primer empleo: no es tu código |
| [Agentes de IA sin desperdicio](skills/agentes-de-ia-sin-desperdicio/SKILL.md) | 30 agentes de IA no son 30 empleados |
| [Monolito o microservicios](skills/monolito-o-microservicios/SKILL.md) | Los microservicios te pueden echar a perder el sistema |
| [Rescate de sistemas viejos](skills/rescate-de-sistemas-viejos/SKILL.md) | Hay gente haciendo dinero con lo que tú no querrías programar |
| [Índices de base de datos](skills/indices-de-base-de-datos/SKILL.md) | Tu sistema va más lento con más datos |
| [Portafolio con datos abiertos](skills/portafolio-con-datos-abiertos/SKILL.md) | ¿Cómo sabe la pantalla cuándo llega el Metrobús? |

## Instalar

```bash
git clone https://github.com/JFabrizzio5/Skills-Jos5Dev-IGTiktok.git
cd Skills-Jos5Dev-IGTiktok
./instalar.sh
```

El instalador enlaza cada skill en `~/.claude/skills`. Si ya tienes una con el mismo nombre, no la toca. También puedes copiar solo la carpeta que quieras.

## Usar

Abre Claude Code en tu proyecto y pídelo normal:

- «Revisa mis pantallas de carga»
- «Mi página se ve hecha con IA, revísala»
- «Ayúdame a entender este código antes de la revisión»

Cada skill trae pasos y reglas cortas. Claude abre solo las que aplican.

## Proponer una regla

Abre un issue con el problema, por qué importa, qué se hace mal y qué harías tú. Antes de mandar un cambio corre:

```bash
python3 pruebas/valida.py
python3 -m unittest discover pruebas
```
