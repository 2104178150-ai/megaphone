# FormFlow: 70 → 74 · FormFlow（收齐啦）：从 70 分到 74 分

[中文](#中文) · [English](#english)

[FormFlow](https://github.com/strawberry-little-bear/FormFlow) (收齐啦) is a platform for collecting sign-ups
and documents, built around one collection task at a time, with a requirements agent and a review agent.
Shared here with the permission of the author, who read and approved this write-up
([FormFlow#1](https://github.com/strawberry-little-bear/FormFlow/issues/1)).

## 中文

2026-11-06，我们用 [Megaphone 检测器](https://2104178150-ai.github.io/megaphone/?repo=strawberry-little-bear/FormFlow)测了 FormFlow，开了一个 issue，提了 3 条：把带日期的开发记录挪出 README、给评审版本打 tag 发 Release、加一个不用安装就能看的演示。作者第二天早上改了第 1 条，第三天上午三条都做完了（前后约 36 小时）：

| 改了什么 | 改之前 | 改之后 | 分数 |
|---|---|---|---|
| 开发记录挪出 README | 544 行；「快速开始」在第 121 行，前面是一整节带日期的交互走查记录 | 约 90 行；走查记录移到 docs，「开始体验」在第 48 行 | −4 |
| 评审版本 | 没有任何 tag 和 Release | v0.1.0 评审快照：固定在评审用的提交上，写了能演示什么、测试结果和已知限制 | +4 |
| 不用安装就能看的演示 | 只能 clone 后跑 `python scripts/start_demo.py`；About 没有网址 | 42 秒产品走查视频（虚构演示数据），README 顶部和 About 都有入口 | +4 |
| **总分** | **70 · 🔉 还需打磨** | **74 · 🔉 还需打磨** | **+4** |

分数用 2026-11-19 的 `audit.py` 测：改之前、改之后两版 README 各测一次，Release 和 About 网址按当时的状态算（改之前都还没有）。

**为什么第 1 条反而是 −4：** 旧 README 有一节「为什么做收齐啦」，新 README 没有单独的「为什么」一节，而检测器把这一节算作加分项。但对第一次来的人，「开始体验」从第 121 行提到了第 48 行，README 从 544 行变成约 90 行。这一条分数看不出来，却是访客最先感觉到的。

后来作者又加了徽章（+3），检测器上是 77 分（2026-12-03 复测仍是 77），这不属于这三条。

## English

On 2026-11-06 we ran FormFlow through the [Megaphone checker](https://2104178150-ai.github.io/megaphone/?repo=strawberry-little-bear/FormFlow) and opened one issue with three suggestions: move the dated development notes out of the README, tag a release for the judges, and add a demo people can watch without installing anything. The author did the first one the next morning and all three by the morning after (about 36 hours in all):

| What changed | Before | After | Points |
|---|---|---|---|
| Development notes out of the README | 544 lines; "快速开始" (quick start) at line 121, after a whole section of dated walkthrough notes | About 90 lines; the notes moved to docs, "开始体验" (try it) at line 48 | −4 |
| A version for the judges | No tags or releases | A v0.1.0 review snapshot pinned to the reviewed commit, with what it demos, test results and known limits | +4 |
| A demo you can watch without installing | Only by cloning and running `python scripts/start_demo.py`; no website in the About box | A 42-second product walkthrough (made-up demo data), linked from the top of the README and the About box | +4 |
| **Score** | **70 · 🔉 Needs polish** | **74 · 🔉 Needs polish** | **+4** |

Scored with `audit.py` on 2026-11-19: once with the README from before the change and once with the README after it, with the release and the About website as they were at the time (neither existed before).

**Why the first fix shows −4:** the old README had a section called 「为什么做收齐啦」 ("why we built FormFlow"); the new one has no separate "why" section, and the checker gives points for one. For a first-time visitor, though, the way in moved up from line 121 to line 48 and the README shrank from 544 lines to about 90. The score cannot see that, but it is the first thing a visitor notices.

The author later added badges (+3), so the checker shows 77 (still 77 on a re-run on 2026-12-03); that is not part of these three fixes.
