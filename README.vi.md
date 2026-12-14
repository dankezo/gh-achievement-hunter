<div align="center"><img src="banner.svg" alt="GH Achievement Hunter" width="100%"/>

[English](README.md) · [Español](README.es.md) · [中文](README.zh-CN.md) · [Русский](README.ru.md) · [Français](README.fr.md) · **Tiếng Việt**

</div>

Kiểm tra achievement trên bất kỳ profile GitHub nào, biết chính xác còn bao
xa tới tier tiếp theo, và nhận kế hoạch săn badge còn thiếu theo cách hợp
lệ. Dành cho người và cho AI agent săn badge thay chủ.

```bash
git clone https://github.com/dankezo/gh-achievement-hunter
cd gh-achievement-hunter
python3 hunter.py plan <username>
```

Không cần cài thêm gì, chỉ Python 3.9+. Đặt `GITHUB_TOKEN` để tăng giới hạn
API; token chỉ gửi tới `api.github.com`, không lưu lại.

| Badge | Cách lấy | Tier |
|---|---|---|
| ⚡ Quickdraw | Đóng issue/PR trong 5 phút sau khi mở | một lần |
| 🤪 YOLO | Tự merge PR của mình không cần review | một lần |
| 🦈 Pull Shark | PR của bạn được merge | 2 / 16 / 128 / 1024 |
| 👯 Pair Extraordinaire | PR merge có commit đồng tác giả | 1 / 10 / 24 / 48 |
| 🧠 Galaxy Brain | Câu trả lời được accept trong Discussions của repo | 2 / 8 / 16 / 32 |
| ⭐ Starstruck | Sao trên một repo bạn tạo | 16 / 128 / 512 / 4096 |
| 💖 Public Sponsor | Sponsor công khai qua GitHub Sponsors (từ 1 đô) | một lần |

Danh mục đầy đủ gồm highlights, badge đã nghỉ hưu và badge bị GitHub tắt:
[docs/CATALOG.md](docs/CATALOG.md). Hướng dẫn từng bước:
[PLAYBOOK.md](PLAYBOOK.md). Skill cho agent: [SKILL.md](SKILL.md).
Cấm spam PR, star ring, co-author giả, tự accept câu trả lời của mình.

MIT
