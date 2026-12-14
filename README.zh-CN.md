<div align="center"><img src="banner.svg" alt="GH Achievement Hunter" width="100%"/>

[English](README.md) · [Español](README.es.md) · **中文** · [Русский](README.ru.md) · [Français](README.fr.md) · [Tiếng Việt](README.vi.md)

</div>

查看任意 GitHub 个人资料的成就，精确知道离下一等级还差多少，并获得
一份合法获取缺失徽章的计划。面向人类，也面向替主人狩猎徽章的 AI 智能体。

```bash
git clone https://github.com/dankezo/gh-achievement-hunter
cd gh-achievement-hunter
python3 hunter.py plan <username>
```

零依赖，仅需 Python 3.9+。设置 `GITHUB_TOKEN` 可提高 API 限额；令牌只发送
到 `api.github.com`，从不保存。

| 徽章 | 获取方式 | 等级 |
|---|---|---|
| ⚡ Quickdraw | 在开启后 5 分钟内关闭 issue 或 PR | 一次性 |
| 🤪 YOLO | 无需审查合并自己的 PR | 一次性 |
| 🦈 Pull Shark | 你作者的 PR 被合并 | 2 / 16 / 128 / 1024 |
| 👯 Pair Extraordinaire | 含共同作者提交的已合并 PR | 1 / 10 / 24 / 48 |
| 🧠 Galaxy Brain | 在仓库 Discussions 中被采纳的回答 | 2 / 8 / 16 / 32 |
| ⭐ Starstruck | 你创建的仓库获得的星标 | 16 / 128 / 512 / 4096 |
| 💖 Public Sponsor | 通过 GitHub Sponsors 公开赞助（1 美元起） | 一次性 |

完整目录（含 highlights、已退役与已停用徽章）：[docs/CATALOG.md](docs/CATALOG.md)。
分步合法路线：[PLAYBOOK.md](PLAYBOOK.md)。智能体技能：[SKILL.md](SKILL.md)。
禁止垃圾 PR、刷星、伪造共同作者、自己采纳自己的回答。

MIT
