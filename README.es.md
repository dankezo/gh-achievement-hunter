<div align="center"><img src="banner.svg" alt="GH Achievement Hunter" width="100%"/>

[English](README.md) · **Español** · [中文](README.zh-CN.md) · [Русский](README.ru.md) · [Français](README.fr.md) · [Tiếng Việt](README.vi.md)

</div>

Consulta los logros de cualquier perfil de GitHub, mira exactamente cuánto
falta para el siguiente nivel y recibe un plan legítimo para cazar las
insignias que te faltan. Para personas y para agentes de IA que cazan por
su dueño.

```bash
git clone https://github.com/dankezo/gh-achievement-hunter
cd gh-achievement-hunter
python3 hunter.py plan <username>
```

Sin dependencias, solo Python 3.9+. Define `GITHUB_TOKEN` para subir el
límite de la API; el token solo se envía a `api.github.com` y nunca se guarda.

| Insignia | Cómo conseguirla | Niveles |
|---|---|---|
| ⚡ Quickdraw | Cierra un issue o PR en 5 minutos desde su apertura | única |
| 🤪 YOLO | Fusiona tu propio PR sin revisión | única |
| 🦈 Pull Shark | PRs tuyos que se fusionan | 2 / 16 / 128 / 1024 |
| 👯 Pair Extraordinaire | PRs fusionados con commit en coautoría | 1 / 10 / 24 / 48 |
| 🧠 Galaxy Brain | Respuestas aceptadas en Discussions de repositorios | 2 / 8 / 16 / 32 |
| ⭐ Starstruck | Estrellas en un repositorio creado por ti | 16 / 128 / 512 / 4096 |
| 💖 Public Sponsor | Patrocina públicamente vía GitHub Sponsors (desde $1) | única |

Catálogo completo con highlights, insignias retiradas y desactivadas:
[docs/CATALOG.md](docs/CATALOG.md). Rutas paso a paso:
[PLAYBOOK.md](PLAYBOOK.md). Skill para agentes: [SKILL.md](SKILL.md).
Nada de PRs spam, anillos de estrellas, coautores falsos ni auto-respuestas.

MIT
