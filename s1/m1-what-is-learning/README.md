# M1 tiered redesign · 2026-12-21

Current page source: `tools/build-m1-m5-tiered.py` with content in `tools/tiered/m1.py` and `tools/tiered/patches.py`. It builds the quest map, three tier pages, rubric and signposts for the old addresses, and updates navigation and wording in the kept lessons. Edit the source, then run it again; do not hand-edit the built pages.

Weeks 8–9 · points 6 / +3 / +1 (Base Camp / Ridge / Summit).
- **Base Camp:** W8 learning story; W9 view of learning (3 points each).
- **Ridge (optional):** two reader concepts used to explain the learner's own experience.
- **Summit (optional):** try one strategy and report the result.

Each Base Camp half: nothing missing = full, one evidence group missing = two-thirds, two or more = one-third. Ridge counts from two-thirds of Base Camp; Summit from two-thirds of Ridge. Work done under the earlier tasks is never redone and no score already given goes down.

Everything below describes the earlier two-task version and is kept as history.

---

# M1 什么是学习 What is Learning? · 样板单元 Model Module

第一学期 W8–9 · 10 分 · ✅ 辅助（允许 AI 辅助，附使用说明）· 每周 ≤ 120 分钟（看/读 40 · 做 60 · 反思 20；2026-08-30 按学生测试 T1–T3 修订）
Semester 1, W8–9 · 10 pts · ✅ Assisted · ≤ 120 min/week (watch & read 40 · do 60 · reflect & log 20; revised 2026-08-30 after the student test, T1–T3)

核心问题 Essential questions：为什么我们应该学习？什么是学习？学习好的人有什么秘密武器吗？

单元目标（= 量规评分行）Module objectives (= rubric rows)：
① 用自己的话界定"学习"，并举例区分有效与无效的学习策略；
② 讲述一次自己的成功学习经历，并归因于具体的方法或条件；
③ 用读本中至少两个概念解释自己的学习经历或学习观。（2026-08-30 按评审 J5 改写：原"至少引用两个概念"是计数规则，不是学习目标）

---

## 网页材料 Materials（共 18 项 18 items）· 状态 Status 2026-08-29：全部已建成并通过本地测试 all built and locally tested；微课位已嵌入成熟材料（Oakley《学会如何学习》B 站中英字幕版、麦克法兰讲座、教师 2021 年讲稿（文字）、Oakley 手册）；待补：大陆播放实测、教师自录替换（可选）micro-lesson slots filled with established materials; pending: mainland play-test, optional self-recorded replacement

### A · 学习者看到的页面 Learner-facing pages（公开发布 published）

| # | 文件 File | 材料 Material | 说明 Notes |
|---|---|---|---|
| 1 | `index.html` | 单元首页 Module overview | 情境引入 → 学完你应能（三条目标）→ 两周地图 → 预计用时 → 本单元的 AI 标注说明 |
| 2 | `w8.html` | 第 8 周页面 Week 8 page | 完整周页面（固定结构：目标 → 用时 → 材料 → 跟做 → 任务 + 量规 + 自评清单 → 自测题 → 反思提示 → 想学更多 → 建议节奏 → 常见问题）。主题：什么是学习；任务 1 |
| 3 | `w9.html` | 第 9 周页面 Week 9 page | 同上。主题：学习好的人的秘密武器；任务 2；单元收尾（✅ 要点 → 💬 停一停 → ➡️ 下一步） |
| 4 | `lesson-1-what-is-learning.html` | 微课 1 文字版 Micro-lesson 1 text | 读本第 02 章导读：学习的定义、三个常见误解（≤ 5 分钟视频 + 完整文字版并列） |
| 5 | `lesson-2-strategies.html` | 微课 2 文字版 Micro-lesson 2 | 有效 vs 无效学习策略（重读、划线、间隔、提取、自我解释等）；配一张对照图（附替代文字） |
| 6 | `lesson-3-learning-story.html` | 微课 3 文字版 Micro-lesson 3 | 教师本人的完整示范故事（2021 年讲稿，中英）+ Oakley 4.1.5 卡哈尔的故事（6 分钟视频，必看）+ 六步结构；六步与"好的归因"同时印在 w8 §5 任务卡片上（W3 / J1b） |
| 7 | `lesson-4-mini-essay.html` | 微课 4 文字版 Micro-lesson 4 | 怎样写"我的学习观"：结构模板、引用读本概念的写法、AI 使用说明怎么写 |
| 8 | `reading.html` | 读本阅读页 Reader page | 第 02 章（必读）全文网页版 + 第 03 / 04 章（选读其一）导读与链接；各章标预计阅读时长 |
| 9 | `activity-sort-strategies.html` | 跟做活动 Follow-along | 浏览器内"策略分类"互动：把 10 种学习行为分到"有效 / 效果有限 / 看情况"三筐（3 张卡取决于条件，检查后写一行"有效的条件是____"，本地保存），即时反馈，不计分 |
| 10 | `task-1-learning-story.html` | 任务 1 说明页 Task 1 | 录 2–3 分钟音频或视频讲一次成功学习经历 → 发布到个人网站；含录制礼仪、隐私提醒、量规（目标 ②）、自评清单、登记链接步骤 |
| 11 | `task-2-my-view-of-learning.html` | 任务 2 说明页 Task 2 | "我的学习观"短文 300–500 字 → 发布到网站；含结构模板、量规（目标 ① ③）、AI 使用说明模板、自评清单 |
| 12 | `rubric.html` | 单元量规 Module rubric | 三行（= 三条目标）× 四级（达标 / 发展中 / 尚未达标 / 证据不足），每格有具体描述；在校学生由导师用，公开学习者自评 |
| 13 | `quiz.html` | 自测题 Self-quiz | 8 题、页内即时反馈、可重做、不计分（W8 用前 4 题，W9 用后 4 题） |
| 14 | `want-more.html` | 想学更多？Extensions | 选学、不计分、不计入 2 小时；全部链接从大陆网络实测；本学期不含 AI 主题 |

### B · 媒体与无障碍 Media & accessibility（`media/`）

| # | 文件 File | 材料 Material |
|---|---|---|
| 15 | `media/scripts.md` | 素材来源表 + 四段微课的录制脚本 Sources table + recording scripts（中英双语，≤ 5 分钟/段），B 站上传后把嵌入代码填回页面 Recording scripts for the four micro-lessons |
| 16 | `media/handouts/` · `media/captions/` · `media/alt-text.md` | Oakley 手册 4 份（中英）；字幕；替代文字 Four Oakley handouts; captions; alt text |

### C · 导师材料 Mentor materials（已移出公开仓库，存于项目文件夹 `../mentor/s1-m1-what-is-learning/` moved out of the public repo to the project-level `mentor/` folder）

| # | 文件 File | 材料 Material |
|---|---|---|
| 17 | `mentor/scoring-sheet.md` | M1 评分表：两项任务如何合成 10 分；登记表列名；常见证据不足的情形 Scoring sheet |
| 18 | `mentor/feedback-bank.md` | 反馈句式库（按三条目标 × 四级）+ 信息控制提醒（边界见导师手册·信息控制节）Feedback phrase bank + disclosure reminder (boundaries in the mentor handbook) |

### 共享组件（仓库级，一次开发，各单元复用）Shared, repo-level（`../../assets/`）
- `site.css`：双语版式（每段文字都有 zh/en 两份；页眉 English / 中文 按钮切换）、600px 以下量规与时间表改为卡片、可放大、屏幕阅读器友好
- `lang.js`：默认语言按浏览器判断——中文浏览器显示中文，其他显示英文（年计划"中文在前"）；学习者按过按钮后以自己的选择为准，保存在自己的浏览器里 Default follows the browser (Chinese for zh browsers, English otherwise); the learner's own choice, once made, wins and is saved in their browser
- `checklist.js`：可勾选自评清单，保存在学习者自己的浏览器
- `quiz.js`：即时反馈自测题；"重做"原地重绘，不刷新页面
- `progress.js`：单元进度条（本地保存）
- 页面模板 `page-template.html`：固定周页面结构

---

## 单元时间预算 Time budget（每周 120 分钟）

| 周 | 看/读 Watch & read | 做 Do | 反思/日志 Reflect & log |
|---|---|---|---|
| W8 | 微课 1–2（15）+ 读本第 02 章（25，只读一种语言）| 起点三行（5）+ 策略分类活动（10）+ 任务 1 提纲与录制（40）+ 发布与登记（5）| 自测（5）+ 三行日志（15）|
| W9 | 微课 3–4（20，含微课 3 的 6 分钟视频）+ 第 03 章（20）或第 04 章（25）| 草稿三句（10）+ 任务 2 写作（40）+ 发布与登记（5）| 自测（5）+ 提取式收尾 + 日志（15）|

## 修订记录 Revisions
- 2026-08-30：按 `feedback/s1-m1-what-is-learning_tongxue_2026-08-30.md` 与 `review/s1-m1-what-is-learning_jonassen_2026-08-30.md` 修订；逐条回应见 `feedback/s1-m1-what-is-learning_xiaobai-response_2026-08-30_r2.md`。留到 M2–M3 建设时处理：J2（提取实验入必做）、J7（任务 1 听众与对照样本）、J8（W10–W14 回访"我打算换掉的策略"）。

## 开发顺序 Build order
1. 共享组件与页面模板（一次性）→ 2. `rubric.html`（先定评分行，其余材料对准它）→ 3. `w8.html` / `w9.html` 骨架 → 4. 微课文字版与读本页 → 5. 任务页、自测、跟做活动 → 6. 脚本与字幕 → 7. 导师材料 → 8. 学生视角全流程质检（手机端 + 字幕）
