<div align="center"><img src="banner.svg" alt="GH Achievement Hunter" width="100%"/>

[English](README.md) · [Español](README.es.md) · [中文](README.zh-CN.md) · **Русский** · [Français](README.fr.md) · [Tiếng Việt](README.vi.md)

</div>

Проверяйте достижения любого профиля GitHub, точно знайте, сколько осталось
до следующего уровня, и получайте честный план охоты за недостающими
значками. Для людей и для ИИ-агентов, которые охотятся за владельца.

```bash
git clone https://github.com/dankezo/gh-achievement-hunter
cd gh-achievement-hunter
python3 hunter.py plan <username>
```

Без зависимостей, только Python 3.9+. Задайте `GITHUB_TOKEN`, чтобы поднять
лимит API; токен отправляется только на `api.github.com` и не сохраняется.

| Значок | Как получить | Уровни |
|---|---|---|
| ⚡ Quickdraw | Закрыть issue или PR в течение 5 минут после открытия | разовый |
| 🤪 YOLO | Слить свой PR без ревью | разовый |
| 🦈 Pull Shark | Ваши PR, которые слили | 2 / 16 / 128 / 1024 |
| 👯 Pair Extraordinaire | Слитые PR с коммитом соавтора | 1 / 10 / 24 / 48 |
| 🧠 Galaxy Brain | Принятые ответы в Discussions репозиториев | 2 / 8 / 16 / 32 |
| ⭐ Starstruck | Звёзды на созданном вами репозитории | 16 / 128 / 512 / 4096 |
| 💖 Public Sponsor | Публичный спонсор через GitHub Sponsors (от $1) | разовый |

Полный каталог с highlights, снятыми и отключёнными значками:
[docs/CATALOG.md](docs/CATALOG.md). Пошаговые честные маршруты:
[PLAYBOOK.md](PLAYBOOK.md). Скилл для агентов: [SKILL.md](SKILL.md).
Никакого спама PR, колец звёзд, фейковых соавторов и самопринятых ответов.

MIT
