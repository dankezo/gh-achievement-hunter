# gh-achievement-hunter 中文要点（catalog / playbook）

本文是 [docs/CATALOG.md](CATALOG.md) 与 [PLAYBOOK.md](../PLAYBOOK.md) 要点的中文翻译与整理，方便中文用户快速理解。完整且权威的版本仍以英文原文为准；如有出入，请以原文为准并欢迎指正。

## 基本原则（house rules）

- 只做**真实工作**：真实代码、真实文档、真实回答、真实结对。
- 不买星、不互刷、不灌水、不编造共同署名。
- 勋章是真实贡献的副产品，而不是靠空操作刷出来的。
- 本项目零依赖、只读：只抓取公开主页并解析勋章数据，绝不写入任何账号。

## 勋章目录要点（catalog）

> 说明：GitHub 并未完整公开所有勋章的精确触发条件，下表档位来自社区长期记录（`unverified`：未在本文逐项实测复核），请以自己主页的实际显示为准，不要提前声称到账。

| 勋章 | 触发方式（要点） | 档位（社区记录） |
| --- | --- | --- |
| Pull Shark | 合并的 Pull Request 数量 | x2=2，x3=16，x4=128，x5=1024 |
| Pair Extraordinaire | 共同署名（co-authored）的提交被合并进 PR | 基础=1，x2=10，x3=24，x4=48 |
| Galaxy Brain | 在公开仓库的 Q&A Discussions 中回答被标记为接受 | 基础=2，x2=8，x3=16，x4=32 |
| Starstruck | 你拥有的仓库获得的 Star 数 | 基础=16，x2=128，x3=512，x4=4096 |
| Quickdraw | 在 5 分钟内关闭 Issue 或 PR | 一次性 |
| YOLO | 未经 Review 直接合并 PR | 一次性 |
| Public Sponsor | 通过 GitHub Sponsors 公开赞助开源维护者 | 一次性（付费路线） |
| Pro | 订阅 GitHub Pro | 一次性（付费路线） |
| Developer Program Member | 加入 GitHub Developer Program | 一次性 |
| Security Advisory Credit | 为公开仓库的安全公告做出被致谢的贡献 | 一次性 |
| Mars 2020 Contributor / Arctic Code Vault Contributor | 历史项目贡献（已结束，新人无法再获得） | 历史勋章 |

注意：Galaxy Brain 只认**公开仓库 Discussions** 里被接受的回答；在 GitHub Community 论坛（orgs/community）的回答自 2024 年 2 月起不再计入（`unverified`：以 GitHub 官方说明为准）。

## 行动手册要点（playbook）

1. **先看清自己缺什么**：用本工具查看当前勋章与下一档进度，优先补“差一点”的，而不是从零硬刷。
2. **Pull Shark**：把真实改进拆成小而完整的 PR（文档修正、翻译、小功能、测试），每个 PR 都能独立审查与合并。
3. **Pair Extraordinaire**：找真实伙伴结对：先在 Discussion/Issue 里谈好具体改动分工，对方提供其 GitHub no-reply 邮箱，提交时加 `Co-authored-by:` trailer，合并后核对提交是否显示双方头像。不要为没参与工作的人署名。
4. **Galaxy Brain**：只回答自己确信答对的 Q&A，写清环境、命令与验证方法；已有完整回答的题目不要重复灌水；结尾礼貌请提问者标记接受。
5. **Starstruck**：靠仓库本身的价值自然获得 Star（清晰的 README、解决真实问题、持续维护），不索要、不互刷。
6. **节奏**：宁可慢而真实。空提交、灌水回答、互刷 Star 一旦被识别，反而可能让账号与勋章都受影响。

## Linux 实操

以下命令面向 Linux / 家庭服务器用户。标注 `unverified` 的内容表示本文作者未在提交环境中实际运行验证，请在你自己的机器上先小范围测试。

### 1. 查看自己的 GitHub no-reply 邮箱

- 网页方式：GitHub 设置 → Emails → 勾选“Keep my email addresses private”后，页面会显示形如 `ID+用户名@users.noreply.github.com` 的地址。
- 命令行方式（`unverified`）：用 GitHub CLI 查询当前账号信息，再按 `ID+login@users.noreply.github.com` 的格式拼出 no-reply 邮箱：

  ```bash
  gh api user --jq '"\(.id)+\(.login)@users.noreply.github.com"'
  ```

### 2. 为某个仓库配置提交邮箱（保护隐私）

```bash
git config user.email "ID+用户名@users.noreply.github.com"
git config user.name "你的名字"
```

这样公开仓库的提交历史里不会出现你的私人邮箱。

### 3. 提交时添加共同署名 trailer

共同署名必须写在 commit message 末尾，前面空一行，格式严格如下：

```text
docs: add Chinese highlights and Linux section

Co-authored-by: partner-name <ID+partner-name@users.noreply.github.com>
```

用命令行提交时可以这样写（`unverified`）：

```bash
git commit -m "docs: add Chinese highlights and Linux section" \
  -m "Co-authored-by: partner-name <ID+partner-name@users.noreply.github.com>"
```

### 4. 推送前验证 trailer 是否正确

```bash
# 查看最近一次提交的完整 message，确认 Co-authored-by 行在末尾且拼写无误
git log -1 --format=%B

# 只提取共同署名行（unverified）
git log -1 --format=%B | grep -i '^Co-authored-by:'
```

常见错误：`Co-authored-by` 拼写错误、邮箱不是对方的 no-reply 邮箱、trailer 前面没有空行、把 trailer 写进了正文中间。推送开 PR 后，再到 PR 的 Commits 页核对提交是否显示双方头像；只显示一人说明署名未生效，应在合并前修正。

### 5. 家庭服务器用户的真实贡献来源

把家里的 Linux 小服务器（树莓派、旧电脑、NAS）的真实运维笔记沉淀成仓库：Docker Compose 配置、备份脚本、systemd 定时任务等（务必去掉密码、内网地址等私密信息）。每次真实改进走一个 PR，既是可复用的生活记录，也自然积累 Pull Shark；踩过的坑（SSH、Docker 挂载权限、systemd 自启、家庭网络 DNS）正是回答 Q&A、争取 Galaxy Brain 的好素材。

---

翻译与整理：security-zjt（经维护者审查后合并）。欢迎中文用户补充与指正。
