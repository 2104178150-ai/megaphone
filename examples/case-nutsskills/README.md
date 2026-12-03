# NutsSkills: 75 → 79 · NutsSkills：从 75 分到 79 分

[中文](#中文) · [English](#english)

[NutsSkills](https://github.com/PeanutGT/NutsSkills) is a collection of Claude skills: exam-revision PDFs,
locally generated background music, songs turned into Minecraft note blocks, and a software-engineering
workflow. Shared here with the permission of the author, who read and approved this write-up
([NutsSkills#14](https://github.com/PeanutGT/NutsSkills/issues/14)).

## 中文

2026-11-06，我们用 [Megaphone 检测器](https://2104178150-ai.github.io/megaphone/?repo=PeanutGT/NutsSkills)测了 NutsSkills：75 分。我们开了一个 issue，提了 3 条：给 music-studio 放两三段试听、给 `skills/music-studio/` 补一个 README、把 About 简介缩成一句并跟上新加的 nuts-engineering。大约 10 小时后，作者改了后两条：

| 改了什么 | 改之前 | 改之后 | 分数 |
|---|---|---|---|
| About 简介 | 232 个字符，只提了两个套组，搜索结果里后半句被截断 | 一句总括（当时 83 个字符），三个套组都提到了 | +4 |
| 话题 | — | 加了 `software-engineering`、`code-review`、`software-development` | 0（原来的话题已经够数） |
| `skills/music-studio/README.md` | 文件夹里只有 SKILL.md、CHANGELOG 和脚本 | 中英文两份：显卡和显存分级、安装、用法、仪表板截图 | 0（检测只看根目录的 README） |
| 根 README 里「见各自文件夹的 README」那句 | music-studio 文件夹里其实没有 README | 写清楚每个套组的 README 在哪 | 0 |
| **总分** | **75 · 🔊 就差一点** | **79 · 🔊 就差一点** | **+4** |

2026-11-18 我们用 `audit.py` 把改之前、改之后两版根目录 README 各测了一次，两次分数一样，差别只在 About 简介。2026-12-03 复测，仍是 79 分。

**分数只涨了 4 分，但对访客最有用的是 music-studio 的 README。** 从合集表格点进 music-studio，现在先看到的是要什么显卡、怎么装、怎么用，而不是一堆脚本。Megaphone 的分数只看根目录的 README 和仓库设置，这一类改动目前算不进去。

**还没做的：** issue 里的第 1 条（放试听），作者还在准备。

## English

On 2026-11-06 we ran NutsSkills through the [Megaphone checker](https://2104178150-ai.github.io/megaphone/?repo=PeanutGT/NutsSkills): 75. We opened one issue with three suggestions: add two or three audio samples for music-studio, give `skills/music-studio/` a README, and cut the About description to one line that also covers the new nuts-engineering suite. About ten hours later the author had done the last two:

| What changed | Before | After | Points |
|---|---|---|---|
| About description | 232 characters, naming only two suites; the second half was cut off in search results | One summary line (83 characters at the time) naming all three suites | +4 |
| Topics | — | Added `software-engineering`, `code-review` and `software-development` | 0 (there were already enough) |
| `skills/music-studio/README.md` | The folder held only SKILL.md, a CHANGELOG and scripts | Chinese and English READMEs: GPU and VRAM tiers, install, usage, a dashboard screenshot | 0 (the score only reads the root README) |
| The root README's "see each folder's README" line | music-studio had no README to see | Says where each suite's README is | 0 |
| **Score** | **75 · 🔊 Almost there** | **79 · 🔊 Almost there** | **+4** |

On 2026-11-18 we re-ran `audit.py` on the root README from before and after the change: both give the same score, so the whole difference is the About description. A re-run on 2026-12-03 still gives 79.

**The score moved by 4, but the most useful fix for visitors was the music-studio README.** Click music-studio in the suite table and you now see which GPU you need, how to install it and how to use it, not a folder of scripts. Megaphone's score only reads the root README and the repo settings, so it cannot see this kind of fix yet.

**Still open:** the first suggestion (audio samples) — the author is still preparing them.
