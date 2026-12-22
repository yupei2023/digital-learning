# M2 tiered redesign · 2026-12-21

Current page source: `tools/build-m1-m5-tiered.py` with content in `tools/tiered/m2.py` and `tools/tiered/patches.py`. It builds the quest map, three tier pages, rubric and signposts for the old addresses, and updates navigation and wording in the kept lessons. Edit the source, then run it again; do not hand-edit the built pages.

Week 10 · points 6 / +3 / +1 (Base Camp / Ridge / Summit).
- **Base Camp:** three starting lines and own definition; other side first, then own position with a sourced reason (3 points each).
- **Ridge (optional):** second benefit, second risk with its measure, one reader concept.
- **Summit (optional):** let the letter take one rebuttal, then revise one sentence.

Each Base Camp half: nothing missing = full, one evidence group missing = two-thirds, two or more = one-third. Ridge counts from two-thirds of Base Camp; Summit from two-thirds of Ridge. Work done under the earlier tasks is never redone and no score already given goes down.

Everything below describes the earlier two-task version and is kept as history.

---

# M2 什么是数字化学习 What is Digital Learning?

第一学期 W10 · 10 分 · ✅ 辅助（允许 AI 辅助，附使用说明）· 每周 ≤ 120 分钟（看/读 40 · 做 60 · 反思 20）
Semester 1, W10 · 10 pts · ✅ Assisted · ≤ 120 min/week (watch & read 40 · do 60 · reflect & log 20)

状态 Status 2026-08-30：**全部页面已建成、通过本地检查，十二项设计决定已确认。** All pages built and locally checked; the twelve design decisions are confirmed (see the first section).

---

## 修订记录 r2 Revision log (2026-08-30, after the three reviews)

依据 `feedback/s1-m2-…_tongxue_2026-08-30.md`（L1–L7、V1–V3、W1–W5）、`review/s1-m2-…_jonassen_2026-08-30.md`（J0–J9）、`feedback/s1-m2-…_wukong-review_2026-08-30.md`（D1–D5、L1–L4、W1–W4、V1–V2）修订；逐条回应见 `feedback/s1-m2-what-is-digital-learning_xiaobai-response-r2_2026-08-30.md`。要点：字数 500–800 字；"手机和 AI 二选一"三处可见；第 07 章结尾三段移入必读；读本第 05 / 07 章补全英文全文；对方理由须有来源（问过的人 / 自己的经历 / 读本章节），量规 ①②③ 行同步；范例 C（禁止立场，达标）；自测第 2、6 题改情境题；信的骨架图与名词四格图（纯 CSS）；六张表手机端卡片化；w10 加节内目录、微课 3 移到写信前、登记表说明卡（不再出现 "placeholder"）、页脚指向第 11 周；`mentor/` 移出公开仓库（保留在本地，与 M1 一致）。

## 已定 Decisions (2026-08-30)

ShiFu 已将全部待定事项委托协调者决定（2026-08-30）：以下十二项**全部按已建成的默认值确认**（决定者：ShiFu，经协调者 decided by ShiFu via the orchestrator）。唯一的内容补充：微课 3、任务页、量规页各加一行"立场不计分，理由才计分——强的信可以支持任何一方"。另记录：② 行"先对方后立场"为硬性规则；吴恩达视频保留；大陆播放实测在 W10 前由导师完成（仍标待实测）；登记表占位保留；`mentor/` 留在仓库；"证据不足"门槛与 M1 一致；共享组件事项延后。All twelve confirmed as built; one content addition (the "position is not scored" line on three pages); the other rulings recorded here need no page change.

| # | 事项 Item | 已定 Decision (confirmed as built) | 落点 Where it lives |
|---|---|---|---|
| 1 | 三条目标与分值 Objectives & points | 见下"单元目标"；3 · 4 · 3 = 10，只有一项计分任务 | `index.html`、`w10.html` §1、`rubric.html`、`task-1…html`、`mentor/` |
| 2 | 预算分法 Budget split | 方案 B：看/读 40 · 做 60 · 反思 20（按 M1 实测校准；年计划 §3b 默认为 50 · 40 · 30）| `w10.html` §2、`index.html`、本文件 |
| 3 | 第 07 章范围 Ch. 07 scope | "三无"+"边走边学"必读（2 195 字，约 10 分钟）；"边学边用"选读，折叠在读本页并列入"想学更多" | `reading.html`、`want-more.html` |
| 4 | 第 07 章禁用词 Ch. 07 redaction | 书稿第 460 行改为"我就读的大学位于美国中部时区"；提及前任学校名称的两处改为"早年工作时的老校长""学校的在线教育项目"；三处【图】占位删除。段落均未塌陷，无需 [placeholder]。读本页末尾加了一句说明 | `reading.html` |
| 5 | 立场短文的读者与字数 Audience & length | 给学习者自己学校的公开信（"致我的学校"），**500–800 字 / 350–600 词**（2026-08-30 r2 按 _wukong D1 改）；不必真寄，想寄先给家长看 | `task-1…html`、`lesson-3…html`、`w10.html` §5 |
| 6 | §0 起点 Starting point | 加入：5 分钟写三行（用手机学过什么 · 哪次真学会 · 哪次在刷），从任务写作里出，净增 0 | `w10.html` §0 |
| 7 | 微课视频 Videos | B 站第三方视频，BV 号已经 API 核实：微课 1 吴恩达《MOOC 如何影响个人及社会》（7 min）；微课 3 吴恩达《MOOC 会取代学校吗》（4.5 min）；微课 2 无必看视频，文字版为材料，选看 Lara Boyd（14 min）。教师 2021 年自录绪论视频未剪用 | `lesson-1/2/3`、`w10.html` §3、`media/scripts.md` |
| 8 | 登记表与 mentor/ 位置 Sheet & mentor/ | 与 M1 相同的 `[placeholder: 登记表网址]`（index 第 2 步、w10 清单第 11 条、FAQ、任务页步骤 6）；`mentor/` 暂留公开仓库内，与 M1 的 J0 决定一并处理 | 四处占位；`mentor/` |
| 9 | 手册 Handout | 不做 PDF；五段模板直接放在任务页可复制 | `media/handouts/README.md` |
| 10 | 跟做活动三筐 Three-bin activity | 恢复"看情况"筐（M1 建成时被简化为两筐）；"看情况"卡片检查后要求写"有效的条件是____"，本地保存 | `activity-help-or-hinder.html` |
| 11 | 收尾与日志句干 Wrap-up & log stems | 收尾改提取式（先合上页面写要点，再展开对照）；日志第 1 行"哪个说法改变了我的看法"，第 3 行可选回访 M1 意图 | `w10.html` §7 |
| 12 | "证据不足"门槛 No-evidence gate | 沿用 M1 现状：链接未登记仍列在"规范要求"里。若 M1 的 J9 决定改为导师流程，M2 同步改 | `rubric.html`、`task-1…html` |

另外两项与 M1 相同、不在本单元内解决的事 Two items shared with M1, not solved here：网站默认语言（M1 L1）与手机端表格改卡片（M1 V1）都是共享组件的改动，M2 页面沿用现状，改动时自动受益。

---

核心问题 Essential questions（教纲 v7 + 蓝图 v6）：什么是数字化学习？为什么我应该学会数字化学习？它的利与弊？

单元目标（= 量规评分行）Module objectives (= rubric rows)：
① 用自己的话界定"数字化学习"，并举出两个自身实例（一次帮了你的，一次没帮上或帮倒忙的）；
② 就"学校该不该允许学生用手机 / AI 学习"表明立场，先写出对方最强的理由，再用读本概念或亲身经历支持自己的立场；
③ 说明数字化学习的两项优势与两项风险，并为每项风险提出一条自己做得到的对策。

English: ① Define digital learning in your own words with two examples from your own life (one that helped, one that didn't); ② Take a position on "should schools let students learn with phones / AI", state the other side's strongest case first, then support your own with reader concepts or personal experience; ③ Explain two benefits and two risks of digital learning, with one mitigation you can actually do for each risk.

目标来源 Provenance：蓝图 v6 §7 M2 三条目标改写——① 保留；② 原为"在辩论中……回应至少两位同伴"，年计划 v2 取消讨论区与辩论，改为个人立场短文，"先写对方最强理由"来自年计划 W10 行；③ 保留，"应对"改为"自己做得到的对策"。

---

## 网页材料 Materials（共 17 项 17 items）· 状态 Status 2026-08-30：全部已建成并通过本地检查 all built and locally checked

### A · 学习者看到的页面 Learner-facing pages（公开发布 published）

| # | 文件 File | 材料 Material | 说明 Notes |
|---|---|---|---|
| 1 | `index.html` | 单元首页 Module overview | 情境引入（火箭发射与泥巴路，教师 2007 年西昌亲历，改写自 2021 年讲稿）→ 核心问题 → 三条目标 → 一周地图 → 预计用时 → AI 标注说明（标签带 `title` 并链到说明）→ 进度条 → 怎么开始（第 2 步含登记表占位）|
| 2 | `w10.html` | 第 10 周页面 Week 10 page | 十段结构 + §0 起点：0 起点 → 1 目标 → 2 用时 → 3 材料 → 4 跟做 → 5 任务 + 自评清单（12 条）→ 6 自测 → 7 三行日志 + 提取式收尾（折叠对照）→ 8 想学更多 → 9 建议节奏 → 10 常见问题（5 条，含不依赖其他页面的发布与登记步骤）|
| 3 | `lesson-1-what-is-digital-learning.html` | 微课 1 文字版 | 远程教育 → 在线教育 → E-learning → 数字化学习；1987 年第一封电子邮件；"三无"；同步 / 异步对照表；嵌入吴恩达视频 |
| 4 | `lesson-2-benefits-and-risks.html` | 微课 2 文字版 | 优势（硬件 / 软件、小白鼠、态度）；风险四项（分心与多任务、能力错觉、来源不可靠、把工具当拐杖）× "长什么样" × "一条做得到的对策"表；"为什么这不是工具好不好的辩论"；选看 Lara Boyd。关于 AI 只引用教纲三条底线 |
| 5 | `lesson-3-position-piece.html` | 微课 3 文字版 | "先替对方说话"规则 + 弱 / 强版本对照；五段模板对应量规行；A / B 两段"发展中 vs 达标"先判断再看答案；AI 使用说明范例；嵌入吴恩达"会取代学校吗" |
| 6 | `reading.html` | 读本阅读页 | 第 05 章全文（必读，约 10 分钟）；第 07 章"三无"+"边走边学"（必读，约 10 分钟）；"边学边用"（选读，折叠）。文字用 2026-08-30 语言修订稿；各章英文导读；时长只标在本页 |
| 7 | `activity-help-or-hinder.html` | 跟做活动 | 10 个场景 → 帮助 / 妨碍 / 看情况；三张"看情况"卡片检查后要求写条件（本地保存，写公开信时回来抄）|
| 8 | `task-1-position-piece.html` | 任务 1 说明页 | 公开信要求、五段模板（可复制）、六步（含自足的发布三步与登记三项）、量规三行摘要 |
| 9 | `rubric.html` | 单元量规 | 三行 × 四级，3 · 4 · 3；规范要求；合成 |
| 10 | `quiz.html` + `quiz-data.js` | 自测题 | 6 题，第 3–5 题为情境题；不计分、可重做（"重做"仍为共享 `quiz.js` 的整页刷新，见 M1 W4）|
| 11 | `want-more.html` | 想学更多 | 第 07 章选读、Microsoft 数字素养安全模块（待实测）、Lara Boyd、Amishi Jha、一周记录实验、给家人讲三无；不含 AI 主题 |

### B · 媒体与无障碍 Media & accessibility（`media/`）

| # | 文件 File | 材料 Material |
|---|---|---|
| 12 | `media/scripts.md` | 来源表（4 个 BV 号，来源 / 许可依据 / 状态）+ 三段微课录制脚本（≤ 5 分钟）+ 未采用素材说明 |
| 13 | `media/alt-text.md` · `media/captions/README.md` · `media/handouts/README.md` | 五张计划配图的替代文字（现页面无位图，对照表均为 HTML）；字幕命名；手册说明 |

### C · 导师材料 Mentor materials（`mentor/`，不公开发布 not published）

| # | 文件 File | 材料 Material |
|---|---|---|
| 14 | `mentor/scoring-sheet.md` | 登记表列名；三行分值；② ③ 行的常见判断；"证据不足"情形；周流程；信息控制（只写"见导师手册"）|
| 15 | `mentor/feedback-bank.md` | 反馈句式库（三行 × 四级 + 日志 + AI 说明 + 结尾）；信息控制提醒不拼写任何禁用词 |
| 16–17 | — | `README.md`（本文件）；`media/handouts/`（占位）|

### 共享组件（仓库级）Shared, repo-level（`../../assets/`）
`site.css` · `lang.js` · `checklist.js` · `quiz.js` · `progress.js` · `page-template.html`——M2 只复用，未改。M2 reuses the shared assets untouched.

---

## 单元时间预算 Time budget（W10 · 120 分钟 · 方案 B）

| 周 | 看/读 Watch & read | 做 Do | 反思/日志 Reflect & log |
|---|---|---|---|
| W10 | 起点三行（5）+ 微课 1–3 视频 + 文字版（15）+ 读本 05 章（10）+ 07 章必读部分（10）= 40 | 分类活动（10）+ 任务 1 写作（45）+ 发布 + 登记（5）= 60 | 自测（5）+ 三行日志 + 提取式收尾（15）= 20 |

阅读估时依据：第 05 章 2 673 字、第 07 章必读部分 2 195 字（按 350 字/分钟 + 概念段 200 字/分钟，各留记句子的余量）；第 07 章选读部分 2 012 字（约 8 分钟）不计入。视频：微课 1 约 7 分钟、微课 3 约 4.5 分钟，文字版各约 2–3 分钟。

选做不计入：第 07 章"边学边用"、想学更多全部条目、Lara Boyd 与 Amishi Jha 视频、双语录一遍。

## 开发顺序 Build order（已完成 done）
1. README → 2. `rubric.html` → 3. `w10.html` → 4. 微课 1–3 与读本页 → 5. 任务页、自测、跟做活动、想学更多 → 6. `media/` → 7. `mentor/` → 8. 检查（链接与锚点、无 console 错误、390px 无横向溢出、页脚措辞、必做 ≤ 120、禁用词扫描、BV 号核实）→ 9. 本地提交，不推送

---

## 来源材料 Source material used（2026-08-30 核对）

| 来源 Source | 用在哪里 Used where | 注意 Caution |
|---|---|---|
| 读本第 05 章 | `reading.html` 全文（修订稿 `Transcripts Revised 文稿修订版/05-….md`，只改语言不改观点）；微课 2 优势侧 | 修订版存疑 2 条（"金不换"；突触 20–25% 无出处），按原文保留 |
| 读本第 07 章 | `reading.html` 前两节必读、第三节选读；微课 1 的"三无"与同步 / 异步 | 按假定 4 删改三处（教师就读院校、前任学校、图片占位）；读本页末尾有一句说明 |
| 2021 年 VoiceThread 讲稿 `教学 Instuction/2 What is online learning/What is online learning? (VoiceThread).docx` | 火箭与泥路 → `index.html` 情境引入（中英改写）；名词梳理 + 1987 年电子邮件 → 微课 1 | 讲稿中介绍教师就读大学、其附属在线高中与前任学校的段落未复用；同文件夹 `.pptx` 与两个来源不明的 mp4 未用 |
| 校本教材第二模块（2023 稿）| 目标 ① "两个自身实例"来自其 2021 目标"回忆自己正式与非正式的在线学习经历" | 同上段落未复用；可汗学院任务不再适用 |
| 蓝图 v6 §7 / §13 / §14 | 目标原文；读本对应表；想学更多的 Microsoft 数字素养条目 | 辩论设计已被年计划 v2 取消 |
| M1 已建页面 | 页面结构、AI 使用说明范例格式、模板格式；微课 2 引用 M1 的"两个条件" | 未改 M1 |
| B 站视频（4 个 BV 号）| 见 `media/scripts.md` | 已经 API 核实存在；开课前从大陆网络实测播放 |

## 从 M1 测试与评估继承的做法 Inherited from M1's test & review
时间：任务估时按首次完成 ×1.5，读本时长只标读本页，时间表含"发布 + 登记"行（T1–T3）· 流程：发布步骤自足、登记表固定占位、结尾不指向空页（W1、W2、W4）· 语言：目标用圆圈数字，✅ 辅助 标签带说明与链接（L4、L5）· 教学法：§0 起点、三筐 + 条件、情境题、提取式收尾、建构句干与回访 M1 意图、真实读者（J1、J4、J6、J3、J10、J8、J7）· 信息控制：`mentor/` 不拼写禁用词，第 07 章删改后上页，想学更多不含 AI 主题（J0）。
