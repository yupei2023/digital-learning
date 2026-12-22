# M4 tiered redesign · 2026-12-21

Current page source: `tools/build-m1-m5-tiered.py` with content in `tools/tiered/m4.py` and `tools/tiered/patches.py`. It builds the quest map, three tier pages, rubric and signposts for the old addresses, and updates navigation and wording in the kept lessons. Edit the source, then run it again; do not hand-edit the built pages.

Weeks 13–14 · points 9 / +4.5 / +1.5 (Base Camp / Ridge / Summit).
- **Base Camp:** W13 six-line map, one real task, two micro-reviews; W14 one artifact (4.5 points each).
- **Ridge (optional):** third micro-review and a real trade-off.
- **Summit (optional):** self-test with the artifact a night later, fix one thing.

Each Base Camp half: nothing missing = full, one evidence group missing = two-thirds, two or more = one-third. Ridge counts from two-thirds of Base Camp; Summit from two-thirds of Ridge. Work done under the earlier tasks is never redone and no score already given goes down.

Everything below describes the earlier two-task version and is kept as history.

---

# M4 数字化学习技术 Digital Learning Technologies

第一学期 W13–14 · 15 分 · ✅ 辅助（允许 AI 辅助文字，附使用说明；作品须本人用工具做）· 每周 ≤ 120 分钟，**含主修外部课程 60 分钟**（年计划 v2.1 §3b"单元周·有外部课 W11–14"：看/读 20 · 做 30 · 反思/日志 10 · 外部 60）
Semester 1, W13–14 · 15 pts · ✅ Assisted · ≤ 120 min/week **including 60 min of the core external course** (Year Plan v2.1 §3b: watch & read 20 · do 30 · reflect & log 10 · external 60)

状态 Status 2026-08-30：**r2 —— 已按同学测试（r1 + r2）与课程评估（首评 + 复评）的全部发现修订**（逐条回应见 `feedback/s1-m4-digital-learning-technologies_xiaobai-response_2026-08-30.md`）。首版（r1）情况如下： 本单元在无人值守流水线中构建：README 草案里原本"待 ShiFu 批准"的每一项，都按草案推荐的选项落实，并逐条列在下方"替 ShiFu 决定的事项"一节，请 ShiFu 过目。标 `[placeholder]` 的地方是真正未知的事实（登记表网址）；标 **待实测** 的链接与工具要等 ShiFu 从大陆网络实测。Built in full (r1) in the unattended pipeline and committed locally, not pushed. Every item the draft README left "pending ShiFu" was resolved by taking the draft's recommended option; each is listed under "Decisions made on ShiFu's behalf" below. `[placeholder]` marks a genuinely unknown fact (the tracking-sheet address); 待实测 marks links and tools awaiting ShiFu's mainland test.

核心问题 Essential questions（教纲 v7 W13–14 行 + 2021 校本教材第四模块改写）：
- 六类数字化学习工具各解决什么学习问题？What does each of the six tool categories do for a learner?
- 工具越多越好吗？——面对一个真实的学习任务，我怎样做出有理由的选择？Are more tools better? Given a real learning task, how do I choose — and say why?
- 我能用自己选的工具独立做出一件东西吗？Can I make something with the tool I chose?

**本单元的特别之处 What makes M4 different**：第一学期唯一"动手做东西"的单元。作品是一件用工具做出来的实物——思维导图、闪卡组，或 ≤ 2 分钟讲解短视频——而且必须服务于学习者自己正在学的主修外部课程（外部课程线 W11–14 每周 1 小时）。2021 版的"线上协作文档"任务按年计划 v2 的"个体学习者"约束取消，改为"用一件工具独立做一件小作品"。The one making module in Semester 1: the artifact is a thing made with a tool, in service of the learner's own core external course; the 2021 shared-doc collaboration task is replaced by an individual artifact.

单元目标（= 量规评分行）Module objectives (= rubric rows)：
① 说出六类数字化学习工具各自解决的学习问题，并为每一类举出一个自己能用到的免费工具例子；
② 围绕主修外部课程里的同一个真实学习任务，试用三类工具各一件，各写一则微评（做什么 · 好在哪 · 卡在哪 · 我会不会继续用），并说明最终选哪一件、为什么；
③ 用所选的那一件工具独立做出一件小作品（思维导图 / 闪卡组 / ≤ 2 分钟讲解短视频），发布到个人网站，并用一两句话说明它帮自己学了什么。

English parallel: ① Name the learning problem each of the six tool categories solves, and give one free tool you could actually use for each; ② For one real task from your core external course, try one tool from each of three categories and write a micro-review of each (what it does · what worked · what got stuck · would I keep using it), then say which one you chose and why; ③ Make one small artifact with the tool you chose (a mind map / a flashcard deck / a ≤ 2-minute explainer video), publish it on your own website, and add one or two sentences on what it helped you learn.

目标来源 Where these come from：蓝图 v6 §7 M4 三条目标与教纲 v7 CLO 4（"在六类数字化学习工具中做出有理由的选择，并用所选工具独立做出作品"）。改动三处：① 加"自己能用到的免费工具"，把"举例"从背名字变成选得着（工具规则：免费、只用邮箱、不用 VPN）；② 把"测评"落到"主修课里的同一个真实任务"，微评四栏是固定格式；③ 按年计划 v2 把"共享文档协作"整个替换为"独立做一件小作品 + 发布到个人网站"，作品三选一照抄年计划 W13–14 行，视频时长按预算方案 B 定为 ≤ 2 分钟。2021 校本教材第四模块另两条目标（检索、线上清晰表达）已由 B5 与 M2 覆盖，只在微课 1 里回访。

分值分配 Points：① 4（4·3·1·0）· ② 5（5·4·2·0）· ③ 6（6·4·2·0）= 15。两项计分任务：任务 1（W13 发布、W14 补第三则后评）= ① + ②（9 分）；任务 2（W14）= ③（6 分）。③ 分最高，因为"做出来并发布"是本单元真正的证据；② 次之，因为"有理由的选择"是 CLO 4 的核心动词；① 是知识层。

---

## 替 ShiFu 决定的事项 Decisions made on ShiFu's behalf — please review

流水线规则：草案里每个待批准项，取草案推荐的选项。每一条都可以推翻；推翻后改 `tools/m4/` 里的片段并重跑生成器即可。Pipeline rule: each pending item took the draft's recommended option. Any can be reversed by editing the fragment in `tools/m4/` and re-running the generator.

1. **三条目标与 4 · 5 · 6 分值**：按草案采用；任务 1（9 分，跨两周，W14 评）+ 任务 2（6 分）。四级分值：① 4·3·1·0，② 5·4·2·0，③ 6·4·2·0。
2. **六类工具清单**：(a) 第 2 类改名"分享与在线文档型"，以个人网站为"做"的载体，不设新工具作业；(b) 第 1 类只教**系统自带录屏（macOS ⇧⌘5 / Windows Win+G / 手机录屏）+ OBS**，剪映 / Canva 国内版（要手机号）只在"注意"列点名"只认得"；(c) **Quizlet 不列**（大陆访问不稳定、产品内含 AI 功能）；第 6 类列 Anki + 纸卡；(d) 幕布、WPS 云功能、NOBOOK、PhET 镜像、Zotero / Anki 同步、Outlook.com 的注册方式全部在页面上标"待核 / 待实测"。
3. **预算方案 B**：作品规格压小——导图 1 中心 + 3 分支（每分支 ≥ 2 叶）/ 闪卡 10 张 / 视频 ≤ 2 分钟。目标 ③ 与量规、任务页、规格卡的措辞同步用 ≤ 2 分钟（草案目标里的"≤ 3 分钟"随之改）。W14 的"做作品"估 17 分钟，并在页面上明说"第一次做，17 分钟只够到能发布"。外部课程 60 分钟不动。**r2 改**：跟做三句的 3 分钟计入"做"栏，"做作品"相应改为 14 分钟（合计仍 30，周合计仍 120——_tongxue L9）；页面上三处"17 分钟"同步改为 14。
4. **第 08 章怎么读**：必读"藏书不等于读书 + 选择的本质是放弃"两节 + 章首引子（约 6 分钟）；"何处惹尘埃"选读（约 3 分钟）。**"把问题扔给某聊天式 AI 工具……"一句删去**，读本页加一条编者注："原文另有一句以某个聊天式工具为例的话，第一学期不讨论这类工具，此处略去；第二学期会回到这一句。"三处北京地名句保留（个人经历，不涉旧机构标识）。**r2 改**：编者注按评估 J7 改为"本版此段略去一句"——不再点名"聊天式工具"、不再预告第二学期（原措辞留此存档）。作者"线上硕士"一段里点名的三个平台和两种阅读软件改为通称（编者注已标）。1978/2017 出版数据段略去，只保留"年均不超过 9 本"一段。英文由课程团队翻译（书稿英文版无第 08 章）。
5. **作品规格与发布形式**：规格如第 3 条；视频发布 = 上传到网站页面或放能打开的文件链接，**不要求上传 B 站**（要手机号）。
6. **微课 1 的视频**：用康康 2019 年《6 个学习必备 App 安利》（BV1UJ41137XG）作"看完分类"素材，页面明说"不是推荐清单"。备选 BV1yesEzuE2Y 已经 API 核实，但标题含"效率提升 1000%"、未看片确认是否含 AI 类 App，未用。单元首页也嵌同一段作选看引入（草案的"教师自录 ≤ 3 分钟"待 ShiFu 有空时替换）。
7. **§0 起点**：加，2 分钟——"装了几个学习类 App，上周真的打开过几个"，两个数字贯穿读本、微课 4 和单元收尾。
8. **第 5 类的示范视频**：Zotero 速通（13:21，偏科研）**移到想学更多**，页面注明"高中生只看安装与抓取两段"；第 5 类在微课 1 只回访 B5（书签、阅读列表），不另配教程视频。
9. **登记表网址**：`[网址将在开课信中公布]`（与 M1、M3 同一待办，保留占位）。**日志句干**：W13 第 1 行"试了两件工具之后，我发现真正卡住我的不是工具，而是____"；W14 第 1 行"做这件作品时，我对主修课的____理解得更清楚了"；第 3 行可选"M3 里改的那一处，这周起作用了吗？"（M3 评估 J1 ②③ 的回访线交接）和 W14"M3 排的时段这四周守住了几次"。
10. **每页配视频**（ShiFu 2026-08-30 的标准指令）：读本页嵌费曼学习法片作选看；任务 1 页嵌 PhET《光的折射》作"一次试用长什么样"选看；任务 2 页嵌 Anki 教程选看；微课 2 嵌系统录屏教程（Windows / Mac 二选一，作示范微评的对象）。均不计入必做分钟（选看）或已计入"看/读"。
11. **讲义形式**：微评四栏模板与作品规格卡做成双语网页（`media/handouts/*.html`，可打印），未另出 PDF——与 M3 的《路》节选同一做法；ShiFu 需要 PDF 时可从浏览器打印。
12. **想学更多**：按草案——IBM SkillsBuild（经外部课程菜单）、Obsidian、番茄工作法、PhET 网站介绍、Zotero、腾讯文档官方教程；"做"栏三条（第二件作品、把地图剩下几类寒假各试一件、删几个图标）。无 AI 主题。
13. **想学更多与读本注释的外链**：读本脚注网址只列出不链接（境外站点，待实测）；IBM SkillsBuild 不直链，经站内菜单页。


### r2 新增决定（2026-08-30 · 按四份报告修订时替 ShiFu 决定 — please review）

14. **J1 / W1 · “有理由的选择”做实（评估的方案 A）**：三件试用工具中**至少两件来自能做作品的第 1、3、6 类**；W13 任务卡新增“第 0 步：先想好下周做哪种作品”；W14 在两件能做作品的工具之间真正选定作品工具。目标 ② 的动词“说明最终选哪一件、为什么”原文保留（未采用方案 B 的改软动词）。同步改动：w13 任务卡 / 自评 / FAQ、w14 开头 / 任务卡 / 自评 / FAQ、task-1 硬性要求与两周步骤、index 两周地图。
15. **J6 / W8 / L6 · 60 分钟的账选定一种说法**：以年计划 v2.1 §3b 为准——试用（12 分钟）与做作品（14 分钟）在“做”一栏，**在外部 60 分钟之外**。页面统一为“紧接着主修课的时段做——另算，不占那 60 分钟”（w13/w14 §2 注与 §9、task-1 步骤、task-2 步骤、index 预计用时）。
16. **J2 · 目标 ① 保持知识层**：目标与量规第 ① 行原文未动；只把 task-1 步骤 1 的“例子从微课 1 的表里挑”改为“优先写自己真的在用 / 真的装了的”，堵住照抄达标。若 ShiFu 想按评估提议把 ① 改写为“六类对着我的主修课”，需同时改目标与量规行——留待 ShiFu。
17. **J3 · 微评的读者**：只加入一句既有事实（第 14 周导师把最常见的“卡在哪”匿名汇总给教师，修订工具表“注意”列——评分表每周流程第 4 条本就如此），加在微课 2 与任务 1 页。“你写的这一行明年会有人读到”这一教师年度承诺**未**替 ShiFu 作出，页面未提“下一届”。
18. **J4 · 作品回用**：W14 日志第 3 行加可选句干“寒假第一次学主修课时打算怎么用它（再考一遍 / 补分支 / 重录）”；M5 成长说明加“这件作品你用过吗”一问，留待 M5 建设时落实（在此记账）。
19. **J5 · W13 日志第 1 行**换为开放观察句干：“让我停下来超过 10 秒的那一步是____（卡的是工具，还是我对内容的理解？）”——不再替学习者下“不是工具”的结论。
20. **J0 / J8 · 自测**：八题正确项位置重排为第 3·1·2·4·2·3·4·1 项（不再全在第一项；未改共享 quiz.js）；第 7 题换为迁移题（装 9 用 1，下一步做哪件）。w14“停一停”的 Kindle 改为“电子书配上有声书”，与读本一致（J0 / L3）。
21. **L11 / W6 · 康康视频六个 App 的文字清单**：按视频高赞评论整理为 墨墨背单词 · 微信读书 · 网易云电台 · 学习强国 · 腾讯文档 · Forest，页面标“名单待核”，中英双语列于微课 1 与活动页——**请 ShiFu 看片核对名单**。
22. **W3 · 官网下载域名**：OBS obsproject.com · XMind xmind.cn · Anki apps.ankiweb.net · Freeplane freeplane.org——只列出、不作链接，均标待实测；并加“搜索结果里的‘高速下载’不要点”的提醒（微课 1 表注、微课 3 教程、任务 1 FAQ）。
23. **W5 · 登记表网址**：占位保留（与 M1、M3 同一待办）。
24. **计时规则冲突（请 ShiFu 裁定）**：流水线要求 _tongxue 报告分钟数，而 _tongxue 的定义（按 ShiFu 的标准）不做时间估计——r1、r2 两轮均按定义拒绝计时，改为核对页面自报数字。两条规则请定其一；本次修订**未**改 _tongxue 的定义。

### ShiFu 裁定落实（2026-08-30 · r3）Implemented under ShiFu's rulings

以下不是"替 ShiFu 决定"，是 ShiFu 已裁定、本轮照办的事项（裁定原文见项目根 `DECISIONS-PENDING-SHIFU_2026-08-30.md` 的「✅ ShiFu 的裁定」表）。

25. **B11 · 微评的读者 = 同学与导师（裁定：同学与导师）**：第 17 条的保守做法作废。课程没有讨论区、不互访网站，所以这条裁定通过课程已有的机制落地——**导师汇编**：第 14 周导师把全班微评汇成一份「同学们的工具推荐」清单（化名 · 工具名 · 一句好处 · 一句卡点，按六类分组），教师合成全班版后邮件发回给每一个人；与第二学期 M7「学习者推荐榜」同构。落点三处：`lesson-2-micro-review.html` 与 `task-1-try-and-review.html` 的读者提示各一句；`mentor/s1-m4-…/scoring-sheet.md` 每周流程新增第 5 条（编发规则：只用化名、不写评价高低、原句照抄、学生说不收就不收）。页面仍**不提"下一届"**——承诺的是每年编发这份清单，这件事导师每年做得到。

---

## 六类工具 The six categories（已落实到 `lesson-1-six-categories.html`）

| # | 类别 Category | 解决什么问题 What it solves | 页面上的免费例子 Examples on the page | 注册 · 手机号 Sign-up · phone（页面均标待实测）| 本单元用法 Role |
|---|---|---|---|---|---|
| 1 | 内容创造型 · 做出来 | 懂了但讲不出来——做成视频 / 图文 | 系统自带录屏 · OBS · WPS 演示（本地）| 不注册 · 不注册 · 本地不登录 | 作品"讲解短视频"的工具；剪映 / Canva 只认得 |
| 2 | 分享与在线文档型 · 放出去 | 做完的东西放哪儿、随处接着写 | 个人网站 · Outlook.com + OneDrive/Word 网页版 · 腾讯文档（只认得）| 已有 · 只用邮箱待实测 · 微信/QQ | 认得即可；"做"= 发布到个人网站 |
| 3 | 知识呈现型 · 画出来 | 一章读完一团，画出来才见结构与空白 | XMind 不登录 · Freeplane · 幕布 | 不登录可用（账号要大陆手机号）· 不注册 · 待核 | 作品"思维导图"的工具 |
| 4 | 沉浸型 · 走进去 | 实验做不了、地方去不了 | PhET · 全景故宫一类 · NOBOOK | 不注册待实测 · 不注册待实测 · 待核 | 只试用、写微评 |
| 5 | 信息检索与管理型 · 找得回 | 存了的找不回来 | 浏览器书签与阅读列表 · Zotero 桌面版 · 必应国内版 / 百度学术 | 不注册 · 不注册（同步邮箱待实测）· 不注册 | 回访 B5，不重教 |
| 6 | 自测与练习型 · 考自己 | 看着都会，合上书就忘 | Anki 桌面版 · 纸卡 + 间隔表 | 不注册（同步邮箱待实测）· 不注册 | 作品"闪卡组"的工具 |

六类地图在页面内用 HTML/CSS 新画（六个方框、六个动词），无图片文件、无品牌；不用 2021 教材里转载的 Dabbagh 原图。

---

## 两周地图 Two-week map

| 周 | 主题 | 学习者做什么 | 计分 |
|---|---|---|---|
| W13 | 六类工具各解决什么问题 | §0 起点（两个数字）→ 微课 1（康康片 + 文字版 + 六类地图）→ 读本第 08 章节选 → 微课 2 微评怎么写（示范微评 + 录屏教程二选一）→ 跟做"六类分类"（12 张卡，3 张看用法）→ **任务 1：六类地图 + 真实任务 + 两则微评，发布** → 自测 4 题 → 三行日志 | 任务 1 = ① + ②，9 分，W14 补齐后评 |
| W14 | 用一件工具做一件小作品 | 微课 3（三种作品各三步，只读一种，只看一段教程）→ 微课 4（费曼片 + 文字版）→ 跟做三句（中心 · 分支/卡/三句 · 工具与去处）→ **任务 1 收尾：第三则微评 + 选择理由** → **任务 2：做出作品，发布，写"它帮我学了什么"** → 自测 4 题 → 三行日志 + 单元收尾（✅ 💬 ➡️ M5）| 任务 2 = ③，6 分 |

---

## 网页材料 Materials（18 项 · 全部已建 all built）

### A · 学习者页面（`course-site/s1/m4-digital-learning-technologies/`，由 `tools/build_m4.py` 从 `tools/m4/*.html` 生成）
| # | 文件 | 材料 | 视频（均经 API 核实）|
|---|---|---|---|
| 1 | `index.html` | 单元首页：藏书三十年引入 → 核心问题 → 三条目标 → 两周地图 → 预计用时（含外部 60）→ AI 标注说明（#ai）→ 进度条 → 怎么开始（登记表占位）→ 选看引入片 | 康康 BV1UJ41137XG（选看）|
| 2 | `w13.html` | 第 13 周，十段 + §0 + 主修课一列 | 康康 |
| 3 | `w14.html` | 第 14 周，十段 + 任务 1 收尾 + 任务 2 + 单元收尾 | 费曼 BV1KL4y1s7jr |
| 4 | `lesson-1-six-categories.html` | 六类地图（自绘）、六类表、"同一工具两类"、这两周只需要三件事 | 康康 |
| 5 | `lesson-2-micro-review.html` | 四栏格式表、示范微评（系统录屏）、选择理由句干 | Game Bar BV1aP41137mu · Mac BV1LY4y1J7vS |
| 6 | `lesson-3-make-one-thing.html` | 三种作品各三步、发布步骤、隐私与版权 | XMind BV1294y1o7r8 · Anki BV1hv4y1L75L · OBS BV1B4uezNEK1 |
| 7 | `lesson-4-land-of-plenty.html` | 2021 问题反问、藏≠用、选择即放弃、做出来的那一刻 | 费曼 |
| 8 | `reading.html` | 第 08 章节选：导语 + 两节必读 + 一节选读 + 注释；中英对照 | 费曼（选看）|
| 9 | `activity-sort-tools.html` | 12 张"工具 + 用法"卡进 6 个筐；3 张双类卡带条件输入（localStorage）| 康康 |
| 10 | `task-1-try-and-review.html` | 工具规则、试用定义、模板、W13 / W14 步骤、量规 ① ②、FAQ | PhET BV1F14y1U7Dc（选看）|
| 11 | `task-2-make-one-thing.html` | 最低规格表、硬性要求、模板、步骤、量规 ③、FAQ | Anki（选看）|
| 12 | `rubric.html` | 三行 × 四级，分值 4 · 5 · 6，规范要求，合成 | — |
| 13 | `quiz.html` + `quiz-data.js` | 8 题情境题，W13 0–3，W14 4–7 | — |
| 14 | `want-more.html` | 读 2 · 看 5 · 做 3；全部待实测；无 AI 主题 | — |

### B · 媒体（`media/`）
| # | 文件 | 材料 |
|---|---|---|
| 15 | `media/scripts.md` | 素材来源表（14 个 B 站条目 + 读本 + 讲义；许可依据、访问状态）+ 四段微课录制脚本（中文，≤ 5 分钟）|
| 16 | `media/handouts/micro-review-template.html` · `media/handouts/artifact-spec-card.html` · `media/captions/README.md` · `media/alt-text.md` | 双语可打印讲义两份；字幕说明；替代文字清单（六类地图为 HTML 图，带双语 aria-label）|

### C · 导师材料（不入公开仓库：`../mentor/s1-m4-digital-learning-technologies/`，与 M1、M3 同一做法）
| # | 文件 | 材料 |
|---|---|---|
| 17 | `scoring-sheet.md` | 登记表列名；分值；W13 只查发布、W14 评三行；20 种常见情形；导师边界（不装软件、不远程）；回访线记录；每周流程；时间预算 |
| 18 | `feedback-bank.md` | 三条目标 × 四级句式 + 工具问题 + 日志 + AI 说明 + 结尾；信息控制提醒只写"见导师手册·信息控制节" |

### 共享组件（仓库级）
- `assets/site.css` · `lang.js` · `checklist.js` · `quiz.js` · `progress.js`——M4 只复用，未改。
- 生成器 `tools/build_m4.py`（项目级 `tools/`，不在公开仓库）：复制 `build_m3.py` 结构，另加 `HANDOUTS` 表把 `tools/m4/handouts/*.html` 包成 `media/handouts/` 页面（浅导航、深一层的相对路径）。改内容改 `tools/m4/` 片段，重跑 `python3 tools/build_m4.py`。
- 课程首页 `index.html` 加了 M4 一行链接（本次提交唯一改动的模块外文件）。

---

## 单元时间预算 Time budget（方案 B）

| 周 | 看/读 20 | 做 30 | 反思/日志 10 | 外部 60 |
|---|---|---|---|---|
| W13 | 起点 2 · 微课 1 视频 7 · 微课 1 文字版 5 · 读本节选 6 | 跟做 5 · 微课 2 3 · 两件工具试用 12 · 两则微评 6 · 发布 + 登记 4 | 自测 3 · 日志 7 | 主修课第三周（真实任务从这里来）|
| W14 | 微课 3 文字版 6 · 所选作品教程 8 · 微课 4 6 | 跟做三句 3 · 第三件试用 + 微评 + 理由 8 · 作品 14 · 发布 + 登记 5 | 自测 3 · 日志 + 收尾 7 | 主修课第四周（作品内容从这里来）|

诚实的估计：按 ×1.5 首次换算，两周实际各约 130 分钟；页面在时间表下方明说"第一次会慢一倍半，没有迟交处罚"。选做不计入：读本第三节、想学更多、第二件作品、各页选看视频。

---

## 检查结果 Checks（2026-08-30，r1）

| 检查 | 结果 |
|---|---|
| `tools/parity_check.py`（14 页 + 2 讲义）| PASS · 0 issues |
| `tools/site_checks.py` 链接与锚点 | PASS（16 页）|
| 禁用词扫描（S1 清单 + 聊天式工具名 / YouTube / Google，含 mentor/ 与 tools/m4/）| PASS（草案 README 的旧命中已随本 README 重写消失）|
| 页脚措辞 · "free" 不在页脚 | PASS |
| 必做分钟 = 120（含外部 60，按页面自身时间表计算）| PASS · w13 items=120 printed=120 · w14 items=120 printed=120 |
| 无头 Chrome console（zh / en）| PASS（16 页 × 2）|
| 390px 无横向溢出（zh / en）| PASS（task-1 两个标签首轮溢出，已缩短后通过）|
| B 站 BV 号 API 核实 | 14 个均 code 0、公开、单 P；大陆播放待实测 |
| 非 B 站外链 | 全部标待实测或不直链 |

## 检查结果 Checks（2026-08-30，r2 修订后）

| 检查 | 结果 |
|---|---|
| `tools/parity_check.py`（14 页 + 2 讲义）| PASS · 0 issues |
| `tools/site_checks.py`（链接锚点 · 禁用词 · 页脚 · 分钟 · 无头 Chrome 双语 · 390px 双语）| PASS（16/16）|
| 两周分钟按页面自身数字复核（含跟做 3 分钟入账）| w13 = 120 ✅ · w14 = 120 ✅（L9 已闭合）|
| 禁用词扫描（模块 + mentor/ + tools/m4/）| 0 命中 |
| 自测正确项位置 | 2·0·1·3·1·2·3·0（J0 已闭合）|

## 待 ShiFu 实测 / 过目 For ShiFu
- 工具注册方式（幕布、WPS 云、NOBOOK、PhET 镜像、Zotero / Anki 同步、Outlook.com）与 14 个 B 站视频的大陆播放。
- 上方"替 ShiFu 决定的事项"13 条，尤其第 3（≤ 2 分钟视频）、第 4（删聊天式工具一句、地名保留）、第 6（康康片）。B11（微评的读者）已由 ShiFu 裁定并落实，见第 25 条。
- 登记表网址（占位，与 M1、M3 同一待办）：工具与栏目已由 ShiFu 授权定稿（腾讯问卷 · 四栏），规格见 `mentor/welcome-letter-spec.md`「登记表规格」一节；**只差 ShiFu 建表后把网址填进开课信**。

## 来源材料 Source material（2026-08-30 核对）
| 来源 | 位置 | 用法 |
|---|---|---|
| 读本第 08 章 | `Transcripts Revised 文稿修订版/08-不要饿死在富饶之地.md`（文字修订版）| 读本页两节必读 + 一节选读；微课 4 与首页引入的语言；英译为本课程自译 |
| 2021 校本教材第四模块 | `../校本教材-在线学习/230217 (2稿) …docx` 第 602–687 行 | 六类定义（改名第 2、6 类）；"金山、铲子和镐头"比喻（微课 1，附比喻失效处）；核心问题"越多越好"反问 |
| 蓝图 v6 §7 / §13 / §14 · 年计划 v2.1 §2 W13–14 · §3b · §6.4 · 教纲 v7 CLO 4 · 外部课程线 v2 触点 3 | 项目文件夹 | 目标、预算、任务定义、禁用词、主修课日志 |
| M3 页面、README、`build_m3.py`、评分表、句式库；M3 评估 (a)(b) 与测试报告 | `tools/m3/`、`course-site/s1/m3-…`、`mentor/`、`review/`、`feedback/` | 结构与措辞模板；回访线句干；导师边界写法 |
| 未找到 | `../教学 Instuction/` 无第四模块教案 / 讲稿；B 站无"六类学习工具"讲解片；书稿英文版无第 08 章 | 微课 1 靠文字版 + 活动；脚本备自录 |
