<div align="center"><img src="banner.svg" alt="GH Achievement Hunter" width="100%"/>

[English](README.md) · [Español](README.es.md) · [中文](README.zh-CN.md) · [Русский](README.ru.md) · **Français** · [Tiếng Việt](README.vi.md)

</div>

Vérifiez les achievements de n'importe quel profil GitHub, voyez exactement
ce qu'il reste avant le prochain palier, et recevez un plan de chasse
légitime pour les badges manquants. Pour les humains et pour les agents IA
qui chassent pour leur propriétaire.

```bash
git clone https://github.com/dankezo/gh-achievement-hunter
cd gh-achievement-hunter
python3 hunter.py plan <username>
```

Aucune dépendance, Python 3.9+ uniquement. Définissez `GITHUB_TOKEN` pour
augmenter la limite de l'API ; le token n'est envoyé qu'à `api.github.com`
et n'est jamais stocké.

| Badge | Comment l'obtenir | Paliers |
|---|---|---|
| ⚡ Quickdraw | Fermer une issue ou PR dans les 5 minutes | unique |
| 🤪 YOLO | Fusionner sa propre PR sans review | unique |
| 🦈 Pull Shark | PRs fusionnées dont vous êtes l'auteur | 2 / 16 / 128 / 1024 |
| 👯 Pair Extraordinaire | PRs fusionnées avec commit en co-auteur | 1 / 10 / 24 / 48 |
| 🧠 Galaxy Brain | Réponses acceptées dans les Discussions de dépôts | 2 / 8 / 16 / 32 |
| ⭐ Starstruck | Étoiles sur un dépôt que vous avez créé | 16 / 128 / 512 / 4096 |
| 💖 Public Sponsor | Sponsoriser publiquement via GitHub Sponsors (dès 1 $) | unique |

Catalogue complet avec highlights, badges retirés et désactivés :
[docs/CATALOG.md](docs/CATALOG.md). Parcours pas à pas :
[PLAYBOOK.md](PLAYBOOK.md). Skill pour agents : [SKILL.md](SKILL.md).
Pas de PRs spam, pas d'anneaux d'étoiles, pas de faux co-auteurs, pas
d'auto-réponses acceptées.

MIT
