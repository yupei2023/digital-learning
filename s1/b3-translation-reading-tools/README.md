# B3 tiered redesign · 2026-12-22

Current page source: `tools/build-b1-b4-tiered.py` with content in `tools/tiered/b3.py` and `tools/tiered/patches_b.py`. It builds the quest map, three tier pages, rubric and signposts for the old addresses, and updates navigation and wording in the kept lessons. Edit the source, then run it again; do not hand-edit the built pages.

Week 4 · points 3 / +1.5 / +0.5 (Base Camp / Ridge / Summit).
- **Base Camp:** reading report: screenshot, two slips, one decision (1.5); back-translation check of one sentence (1.5).
- **Ridge (optional):** compare a second tool, look up one word, say when to use which.
- **Summit (optional):** predict where a long sentence fails, split it, compare.

Each Base Camp half: nothing missing = 1.5, one evidence group missing = 1, two or more = 0.5. Ridge counts from 2 Base Camp points; Summit from 1 Ridge point. Work done under the earlier task is never redone and no score already given goes down.

Everything below describes the earlier single-task version and is kept as history.

---

# B3 翻译与阅读工具 Translation & Reading Tools

第一学期 W4 · 5 分 · 🚫 **独立**（本单元不使用生成式 AI；**翻译工具不视为生成式 AI**——教纲《AI 使用规范》原文，页面多处明示；任务评投入与核对的诚实，不评英语水平）· ≤ 120 分钟（年计划 v2.1 §3b 数字基本功行：微课 25 · 跟做 25 + 任务 50 · 日志 20）
Semester 1, W4 · 5 pts · 🚫 **Independent** (no generative AI; **translation tools do not count as generative AI** — the Syllabus AI policy verbatim, stated plainly on the pages; scored on engagement and honest checking, never on English proficiency) · ≤ 120 min (Year Plan v2.1 §3b Digital Basics row: micro-lessons 25 · follow-along 25 + task 50 · log 20)

状态 Status 2026-08-30：**r1 —— 无人值守流水线整单元建成，本地提交，未推送。** 原本"待 ShiFu 批准"的每一项都按推荐选项落实，逐条列在下方"替 ShiFu 决定的事项"，请 ShiFu 过目。学生页面无任何裸 `[placeholder]`——未知事实（工具网址与外部课程页的大陆连通）一律以"待实测"标签呈现（沿 B2 r2 建立的样式）；视频的大陆播放待 ShiFu 实测。本次提交同时把 B2 第 3 周页尾链接改为直链本单元（了结 B2 README 决定 14 的"即将上线"口径），并在课程首页加了 B3 一行。
Built in full (r1) in the unattended pipeline and committed locally, not pushed. Every would-be "pending ShiFu" item took the recommended option; each is listed under "Decisions made on ShiFu's behalf" below. No raw `[placeholder]` on any student page — genuinely unknown facts (tool addresses' and external course pages' mainland reachability) carry the graceful "to verify" tags in the B2 r2 style; mainland playback of the videos awaits ShiFu's test. This commit also flips B2's Week-3 footer link to point here (closing its "coming soon" wording) and adds the B3 line on the course home.

状态 Status 2026-08-31（r3 · 站点视觉评审跟进）：任务第 3 步由“走微课 2 的四步”改为走微课 2 的**回译回路**（figure 加锚点 `#loop-figure`），并接住这张图比那张四步列表多说的那一句——差异说不清，第 ④ 步通回第 ①，换个工具再走一圈。量规第 ② 行本就评回译，措辞未动；分钟不变（任务 50、总 120）。微课 4「两个限度」对照图**保留为插图**：它判断的是材料，而本任务的材料已被指定为说明性的课程介绍（即左栏），学习者照它分栏只有一个预定答案，不构成真正的自我诊断。落 _jonassen 站点评审 J1。

核心问题 Essential question（教纲 v7 W4 行）：翻译工具能帮我到哪里？Where do translation tools stop helping?

**本单元的特别之处 What makes B3 different**：这是全课程唯一一个**在 🚫 独立周里要求使用工具**的单元——页面反复把界线说透：翻译工具不属于生成式 AI（教纲原句上墙），使用执照是年计划 §3a 那条规则「翻译工具帮你读，不替你写；关键句子回译核对；不粘贴个人信息」。任务读的是**真材实料**：外部课程菜单里语言含英文的九门课的介绍页——为第 6 周试学（B5 线）、第 7 周选课提前踩点；外部链接全部"待实测"，页面给了两级兜底（换一门 → 菜单页英文模式），并把"打不开"本身变成导师收集实测数据的回路。核心方法是**回译核对**（译文 → 回译 → 对照），配一张自绘回译环 SVG，并诚实注明它是"报警器不是判决书"。The only module that REQUIRES a tool inside an 🚫 Independent week — the pages repeatedly draw the line: translation tools are not generative AI (syllabus verbatim on the wall), licensed by the Year Plan §3a rule. The task reads the real thing: English course intros from the external menu, seeding Week 6 sampling and Week 7 choice; all external links are "to verify", with a two-level fallback and mentors harvesting "wouldn't open" reports as first-hand access-test data. The core method is the back-translation check, with a drawn loop SVG and an honest "alarm, not verdict" caveat.

状态 2026-08-30 · **r2 —— 按 _tongxue 首测与 _jonassen 评估修订**（L1–L7 · V1–V2 · W1–W3 · J1–J6 逐条处理，见 `feedback/s1-b3-translation-reading-tools_xiaobai-response_2026-08-30.md`）：量规 ① 行加"诚实对照记录同样满分"通道；删"链接迟登记"扣分项；AI 界线画到「AI 润色 / AI 写作」按钮上；§0 与跟做加"译对了也算发现"分支并新增更难的加试句；反思第 1 行改为亲口回答核心问题；兜底路线改"连读 2–3 门英文介绍合成一段"；报告落点改作品集页；want-more 补"表态句自写英文"练习。新增代决定 24–31（下）。r2: revised from the student test and the curriculum review; new decisions 24–31 below.

单元目标（= 量规评分行）Module objectives (= rubric rows)：
① 用翻译工具读完一段真实的英文课程介绍，并在自己的网站上发布"读后小报告"：一张截图（工具使用中，原文与译文同框，个人信息已打码）+ 三句话指出译文译错或走样之处 + 一句"这门课我想不想试，为什么"；链接登记到登记表（公开学习者：链接存进自己的邮箱）；
② 对介绍里的一个关键句完成"回译核对"，报告里写三行证据：原句 · 回译句 · 一处差异（没发现明显差异的，写明对照过程同样算完成）；
③（不计分 · 完成 ✓）练成"翻译工具包"跟做三幕：整段粘贴通读、回译核对一个句子、词典深挖两个单词（发音 + 例句）；成果留在学生自己设备上。

另有不进量规的知识点（两个局限、单词与整段的判断、朗读工具、不粘贴个人信息），由不计分的自测题显式承接——页面注明"自测题帮你检查，不计分"（沿 B1 r2 · 评估 J2 的口径）。

English parallel: ① Read a real English course intro with a tool and publish the reading report (framed screenshot + three specific sentences + one verdict), link registered; ② the back-translation check on one key sentence, its three evidence lines in the report (an honest "no clear difference, here is how I compared" counts in full); ③ (ungraded ✓) the translation-kit follow-along.

目标来源 Where these come from：年计划 v2.1 §2 W4 行（DeepL / 百度 / 有道 / 腾讯翻译；回译核对；词典与朗读；两个局限与一条规则；任务：用翻译工具读一段英文课程介绍，截图 + 三句话指出译错之处）+ §3a 单元目标 ④ 与"翻译工具清单"（工具五件与规则原文逐字引用）+ 教纲 v7 W4 行（核心问题与任务原文）+ 《AI 使用规范》"翻译工具不视为生成式 AI"条（模块使命明示此句）+ **B1 README"给 B2–B6 构建者的模板说明"**：翻译是可逆动作 → 任务式开场（w4 §0 先译一句带陷阱的英文，理由向学生言明）；照抄"访客的眼睛""得体补救也是内容""向后一周伏笔"；不复制仪式性第二作品与半分档。

分值分配 Points：① 3（3·2·1·0）· ② 2（2·1·0·0）= 5；③ 不计分（完成 ✓）。① 分高，因为"截图 + 三句话"是年计划写明的本周交付；② 单列成行，因为回译核对是本单元真正要立住的习惯，值得一个可检查的位置。

---

## 替 ShiFu 决定的事项 Decisions made on ShiFu's behalf — please review

流水线规则：每个待批准项取推荐选项。每一条都可以推翻；推翻后改 `tools/b3/` 里的片段并重跑 `python3 tools/build_b3.py` 即可。

1. **三条目标与 3 + 2 分值**：见上。报告本体 3 分、回译核对 2 分——回译单列成行，因为它是本单元的核心习惯，且年计划"三句话指出译错之处"实际依赖它才做得出。
2. **第 ② 行不设半分档**（B1 模板说明明写半分档不要照抄）：2 · 1 · 0 · 0——"尚未达标"（报告在而无回译痕迹）与"证据不足"（没有报告）同 0 分不同措辞，量规与评分表按不同回应处理（沿 B2 决定 2 的做法）。
3. **"诚实核对同样满分"写进量规**：对照后没发现明显差异、如实写明过程 → ② 行满分。理由：任务评的是核对的诚实，不是"必须抓到错"；否则等于逼英语弱的学生编造错误、逼英语强的学生在译得好的段落上硬凑——两头都失真。此口径同时写进任务页 FAQ、量规、导师评分表与句式库。
4. **任务材料 = 外部课程菜单的真实英文介绍**（指令要求）：九门语言含英文的课任选。外部链接全部"待实测"，页面设两级兜底：打不开换一门 → 都打不开把菜单页切英文读菜单内介绍（并在报告注明）。两级同分。学生报告里的"打不开"课程名由导师周日汇总给教师——开课前实测的第一手数据（评分表新列）。
5. **腾讯行写"腾讯交互翻译 TranSmart"**（transmart.qq.com，待实测），不写"翻译君"：检索所见翻译君客户端已有告别视频、来源不稳，交互翻译是其网页版后继者；年计划 §3a 写"腾讯翻译"，此为其现行形态。唯一检索到的 TranSmart 演示视频 UP 主已注销，未嵌（media/scripts.md 已记）。若实测 TranSmart 不可达，工具表删行即可，页面其余部分不依赖它。
6. **DeepL = "如果打得开再用"**：工具表末行 + 待实测标签 + w4 FAQ 专条"DeepL 打不开是正常情况"；任务任何一步不依赖 DeepL（年计划"DeepL 网页版（需实测）"的落实）。Google 翻译不列（年计划明文），刻意未用以谷歌为主角的横评视频。
7. **任务式开场（B1 模板说明的执行）**：翻译可逆 → w4 §0"先动手：把一句埋了 a piece of cake 陷阱的英文粘进任何工具"，并向学生说明理由（邮件收不回所以 B1 先彩排；翻译删掉重来所以本周先动手）；跟做页同样直接三幕上手。
8. **跟做三幕 = 8 + 9 + 8**：整段通读（先读原文再看译文的顺序写成硬要求）→ 回译核对（对着课程自写的陷阱段练，differ 处可预期）→ 词典深挖两个词 + 朗读收尾。练习段为课程自写英文（data-neutral 块，双语模式原样呈现），埋三个陷阱：not rocket science、Barbara Oakley、一个带 unless 的长句——三个陷阱分别对应两个局限与关键句练习。
9. **视频与分钟**：微课页与跟做页的短视频（1:40–3:15）计入相应分钟（沿 B1 决定 11 / B2 决定 9）；首页搞笑标志（4:11）与全部补充链接选看不计。共 11 个 B 站条目，全部经 view API 核实（2026-08-30，code 0、公开、单 P）；其中 2 个无简介，内容**待 ShiFu 抽查**（media/scripts.md 已标）。**未选以 AI 为主题的翻译视频**（"AI 翻译神器""大模型翻译"等；第一学期不收 AI 主题资源，这一主题在第二学期第 8 单元）；微课 1 与 B2 同一 UP 主（焱火同学），前后周有连续感。
10. **一张自绘 SVG**：微课 2"回译核对环"（原句 → 译文 → 回译句 → 对照，差异处 = 值得怀疑处）——回译是流程概念，图比文字承载得好（指令允许的"一张新图"）；沿 B1/B2 的 SVG 规范：内联、无品牌、双语标签随语言开关、figure 带 role="img" 与双语替代文字，已记入 media/alt-text.md。
11. **"报警器不是判决书"的诚实教学**：微课 2 与讲义明示回译核对的两条边界（通过≠必对；不符≠必错）——不把核对术教成迷信，这本身是本单元的信息素养底色。
12. **无 reading.html**：蓝图 §13 未给 B 周读本映射（沿 B1 决定 12 / B2 决定 12）；情境引入改用教师校本教材自述的转述（"英文从一门考试的名称变成获取知识的工具"，lesson-1 与单元首页开头；原文中 Google/YouTube 等站名未复用）。
13. **任务 50 分钟的切分**：挑课开页 8 · 工具通读 12 · 回译核对 10 · 截图 + 三句话 + 表态 12 · 发布登记 8。"三句话公式"（原文说__，译文说成__，我是这样发现的__）写进任务页、讲义与导师句式库，防笼统。
14. **报告落点 = 日志页新条目为默认**，新建页面为可选——不发明仪式性第二作品（B1 模板说明），网站结构零新增要求；报告即本周日志的加厚版。三行日志照常写（§7），本周不计分（B2 给日志计分是"第一条"的一次性设计，本周回归常规）。
15. **隐私双线**：截图打码（B2 手艺复用，误放提醒改正不扣分）+ 本周新习惯"不粘贴个人信息进翻译框"（规则第三条，B4 伏笔）。后者进微课 4、讲义、自测题第 5 题与量规规范要求。
16. **自测题（第 6 节）6 题**：情境题（回译核对、翻译工具的课程身份、帮读不替写、专有名词走样、不粘贴个人信息、单词该查词典）；正确项位置 1·3·0·2·1·3，分散无规律。
17. **讲义 = 翻译核对卡**（translation-check-card）：一条规则 · 回译四步 · 两个局限 · 三句话公式 · 工具箱速查——设计成全年读英文时的手边卡，外部课程线 W11–14 直接复用。
18. **导师评分表的新列**："打不开"课程名汇总列（见决定 4）+ 截图原文译文同框 ✓ + 回译三行 ✓ + 本周日志有新条目 ✓（顺看不计分）；每生约 8 分钟。明写"评核对的诚实，不评英语水平""笨拙不是问题，'太流利'才需要核对"。
19. **页尾链接口径**：w4 页尾按惯例写"回到课程首页（B4 · 第 5 周即将上线）"；B2 w3 页尾同步改为直链本单元 w4（源片段 `tools/b2/w3.html` 已改、B2 重新生成，git 确认仅 w3.html 有差异）。课程首页在 B2 行后加 B3 一行——本次提交仅有的两处模块外改动。
20. **缓冲周 FAQ**：国庆周通常落在 W3–W5 之间（年计划 §5），w4 FAQ 照 B2 决定 15 的口径加"赶上长假"条，只指日历页、不写日期。
21. **向后伏笔**：B4（"不粘贴个人信息"= 下周主题预告，微课 1、微课 4、FAQ、日志第 3 行四处埋线）、B5/W6（任务 = 试学踩点，任务页与 want-more 明写）、W7（选课）、W11–14（每周一小时外部课程用同一套"读—核—报"动作，讲义与导师结束语明写）。
22. **公开学习者口径**：链接不登记，发进自己邮箱（主题"我的读后小报告 · 化名"），量规自评记入日志；任务页 FAQ 给了"给家里人讲一处走样"的选做建议（沿 B2 决定 27 家人参观的思路，讲得清 = 学得会）。
23. **命名**：文件夹 `b3-translation-reading-tools`；页面 lesson-1-your-translation-toolbox / lesson-2-back-translation-check / lesson-3-words-vs-passages / lesson-4-two-limits-one-rule / activity-translation-kit / task-1-read-a-course-intro；讲义 translation-check-card。

r2 新增（2026-08-30，落实 _tongxue / _jonassen 两份报告）：

24. **量规 ① 行加"诚实对照"通道**（L1/J2，两报告共同的 P1）：达标格明写——三句话可部分或全部换成诚实的对照记录（写明用了哪两个工具、怎样对照过、最接近可疑的一两处），同样满分 3 分。通道宽度取 _jonassen 提议的折中（部分或全部可换 + 仍指出最接近可疑处）；w4 FAQ、任务页公式卡、讲义、导师评分表、句式库六处同口径。**最终措辞归 ShiFu**。
25. **删 ① 行"或链接迟登记"扣分项**（J1）：年计划"无迟交政策"为准，页面"晚发布不扣分"成为唯一口径；0 分格补"补登记、修好后随时补评"（沿 ② 行既有口径）；评分表"备注记'迟交'"改为"备注记登记日期"。**评分政策归 ShiFu**。
26. **AI 界线画到按钮上**（J3）：微课 1 工具表下、微课 4"为什么不算生成式 AI"卡、讲义速查各一句——「页面上的 AI 润色 / AI 写作按钮属于生成式 AI，本周不用；翻译按钮本身不是」。操作性措辞，不提任何后续学期安排。**AI 口径归 ShiFu**。
27. **"译对了也算发现"分支 + 更难加试句**（L2/J4）：§0 与跟做第一、二幕各加诚实分支（译对 = 亲眼确认，也是核对）；§0 新增一句课程自写、无人引用过的嵌套长句（unless + 双重否定）作加试，保证至少一处可见走样的概率；"开课前真跑百度/有道实测陷阱句"已记入 `mentor/welcome-letter-spec.md` 新增的"开课前实测清单"。**教学内容与实测批次归 ShiFu**。
28. **反思第 1 行改答核心问题**（J5）："翻译工具帮我到了哪里？从哪里开始必须靠我自己？"——感觉句并入可选半句。**反思提示归 ShiFu**。
29. **兜底路线加厚**（J6）：w4 FAQ 与任务硬性要求均改"连读菜单内 2–3 门课的英文介绍合成一段（凑足 3–6 句）"，顺手完成第 6 周"浏览至少三门课"的踩点。
30. **报告落点改作品集页**（W1；修订本页决定 14）：与 B2"三个房间"分工一致——作品住作品集（新条目或新建一页都行），日志页照常一周一条三行日志，登记链接指报告。任务步骤 5、硬性要求、w4 §7、自评 c9、评分表五处同改。
31. **小修集**：want-more"做"新增"把表态那句自己写成英文"（L3，令自测第 3 题的指向为真）；"读"注明三门中国大学MOOC纯中文课的英文练习场位置（L7）；三句话公式单拎成底色卡（V1）；任务步骤 3 加"关键句单独粘贴再回译"半句（W2）。**V2（时间表五列手机上要横滑）本轮未改**：五列时间表是 B1–B6 共用模板，动结构属全站设计——是否"合计并进表头"请 ShiFu 定。另：_jonassen 问题 2（B3 表态句与 W7 选课的关系、B6 是否回访）为教学决定，待 ShiFu，B6 建设前定即可。

---

## 一周地图 The week's map

| 周 | 主题 | 学习者做什么 | 计分 |
|---|---|---|---|
| W4 | 工具帮你读，眼睛帮你核 | §0 先动手译"猫狗雨"句 → 微课 1 工具箱五件 → 微课 2 回译核对 → 微课 3 单词与整段 → 微课 4 两个局限与一条规则 → 跟做"翻译工具包"（通读 + 回译 + 词典）→ **任务：用工具读一门英文课的介绍，发布读后小报告（截图 + 三句话 + 回译三行 + 表态），登记链接** → 自测 6 题 → 三行日志 | ① + ② = 5 分；③ ✓ |

## 网页材料 Materials（18 项 · 全部已建 all built）

### A · 学习者页面（`course-site/s1/b3-translation-reading-tools/`，由 `tools/build_b3.py` 从 `tools/b3/*.html` 生成）
| # | 文件 | 材料 | 视频（微课/跟做页计入分钟，其余选看；均经 API 核实）|
|---|---|---|---|
| 1 | `index.html` | 单元首页："英文不该是门槛" → 核心问题 → 三条目标 → 一周地图 → 预计用时 → AI 标注（#ai，教纲原句上墙）→ 进度条 → 怎么开始 | 搞笑误译标志 BV1ws41127VF（4:11，选看）|
| 2 | `w4.html` | 第 4 周，十段 + §0"先动手"（可逆动作先试后学 + 猫狗雨陷阱句）| 微信翻译 BV1nvXUBMEM6（2:34，微课 1 同段）|
| 3 | `lesson-1-your-translation-toolbox.html` | 教师自述引入 + 五件工具表（百度 / 有道 / 腾讯交互 / 微信 / DeepL 待实测）+ "不用注册"即知识（B4 伏笔） | BV1nvXUBMEM6（2:34）|
| 4 | `lesson-2-back-translation-check.html` | 回译核对四步 + 自绘"回译环"SVG + "报警器不是判决书"诚实说明 | 回译精读法 BV1Ba4y1U7dm（3:15）|
| 5 | `lesson-3-words-vs-passages.html` | 三种时刻表（单词/整段/朗读）+ 判断口诀 + Edge 朗读选看链接 | 查英语词典 BV1s54y1K7Ze（2:43）|
| 6 | `lesson-4-two-limits-one-rule.html` | 局限一（成语与专有名词）+ 局限二（长句丢逻辑）+ 一条规则逐条讲 + "为什么不算生成式 AI" | 机器翻译一分钟 BV1RW411C7Nv（1:40）|
| 7 | `activity-translation-kit.html` | 跟做三幕：整段通读（8）→ 回译核对（9）→ 词典深挖 + 朗读（8）；课程自写陷阱段；全程留在自己设备 | 有道截屏翻译 BV1V64y1D7cg（2:31）|
| 8 | `task-1-read-a-course-intro.html` | 硬性要求 · 五步 · 三句话公式 · 评分摘要 · FAQ（挑不出错/页面打不开/英语很好/写中文还是英文/截图隐私/公开学习者）| BV1V64y1D7cg（选看，跟做同段）|
| 9 | `rubric.html` | ① ② 计分行四级 + ③ 完成行 · 规范要求（隐私 + 独立界线）· 合成 | — |
| 10 | `quiz.html` + `quiz-data.js` | 6 题情境题；正确项 1·3·0·2·1·3 | — |
| 11 | `want-more.html` | 读 1（菜单英文模式重读）· 看 4 · 做 3；全部选做；无 AI 主题 | — |
| 12 | `media/handouts/translation-check-card.html` | 双语可打印讲义"翻译核对卡"（一条规则 / 回译四步 / 两个局限 / 三句话公式 / 工具箱速查 + 求助姿势）| — |

### B · 媒体（`media/`）
| # | 文件 | 材料 |
|---|---|---|
| 13 | `media/scripts.md` | 素材来源表（11 个 B 站条目 + 校本教材转述 + 年计划工具清单 + 自绘 SVG + 练习段 + 讲义；许可依据、访问状态）+ 四段微课录制脚本 + 刻意不用清单（AI 框架视频、已注销 UP 主、谷歌主角横评、旧配图）+ "未找到"记录 |
| 14 | `media/alt-text.md` · `media/captions/README.md` | SVG 与各表格的替代文字清单；字幕说明 |

### C · 导师材料（不入公开仓库：`../mentor/s1-b3-translation-reading-tools/`，与 M0–B2 同一做法）
| # | 文件 | 材料 |
|---|---|---|
| 15 | `scoring-sheet.md` | 本周特别之处（独立周用工具的口径、评诚实不评英语、"打不开"数据回路）；登记表列；分值；隐私检查（截图 + 顺访全站）；常见情形（笼统句、没同框、纯中文课、代写文风、DeepL）；回信四要素（引用学生的具体发现）；每周流程；边界；时间预算 |
| 16 | `feedback-bank.md` | 引用式开头 + 隐私句 + ①② 行各级句式（含"诚实无差异版"满分句）+ 表态只读不评句 + 期待下周的结尾 |

### 共享组件（仓库级）
- `assets/site.css` · `lang.js` · `checklist.js` · `quiz.js` · `progress.js`——B3 只复用，未改。
- 生成器 `tools/build_b3.py`（项目级 `tools/`，不在公开仓库）：复制 build_b2.py 结构，NAV 四项（单元首页 · 第 4 周 · 量规 · 自测）。改内容改 `tools/b3/` 片段，重跑 `python3 tools/build_b3.py`。
- 模块外改动仅两处：课程首页 `index.html` 加 B3 一行；B2 `w3.html` 页尾改直链（源片段 `tools/b2/w3.html` 同步改，B2 重新生成后 git 确认仅此一页有差异）。

---

## 单元时间预算 Time budget（§3b 数字基本功行：微课 25 · 跟做 25 + 任务 50 · 日志 20）

| 微课 25 | 跟做 25 | 任务 50 | 反思/日志 20 |
|---|---|---|---|
| 工具箱 7 · 回译核对 6 · 单词与整段 6 · 两个局限一条规则 6 | 整段通读 8 · 回译核对 9 · 词典深挖 8 | 挑课开页 8 · 工具通读 12 · 回译核对 10 · 截图 + 三句话 + 表态 12 · 发布登记 8 | 自测题（第 6 节）5 · 三行日志 15 |

诚实的估计：首次"工具阅读"×1.5（页面明说）；读英文别赶周日晚（建议节奏注明理由）。选做不计入：首页搞笑标志（4:11）、Edge 朗读链接、want-more 全部、任务页复用视频。

## 检查结果 Checks（r1 · 2026-08-30）

| 检查 | 结果 |
|---|---|
| `tools/parity_check.py`（12 页 + 1 讲义 + B2 w3 + 课程首页，含 SVG 双语标签与 data-neutral 练习段）| PASS · 14 文件 · 0 issues（首轮 2 处，已修复重验）|
| `tools/site_checks.py`（链接锚点 · 禁用词 · 页脚 · 无头 Chrome 双语 console · 390px 双语无溢出）| PASS · 14/14 页（首轮任务页 390px 溢出 1 处，已缩短标签重验）|
| 必做分钟 = 120（w4 时间表中英两版脚本逐项复核：25+25+50+20）| PASS · 中英均 items 合计 120 · printed 120 |
| 禁用词扫描（S1 清单：模块 + media + mentor/s1-b3 + tools/b3）| PASS · 0 命中 |
| 页脚措辞 · "free" 不在页脚 | PASS |
| checklist.js / quiz.js / progress.js 行为（无头 Chrome 双语加载无 console 错误；自测 6 题、自评清单 10 项、进度条均渲染）| PASS |
| B 站 BV 号 API 核实（浏览器 UA + Referer，view API）| 11 个条目均 code 0、公开、单 P（2026-08-30）；**大陆播放待 ShiFu 实测**；2 个无简介待抽查 |
| 非 B 站外链 | 5 条工具网址（百度/有道/TranSmart/DeepL×1/菜单内九门课页）均已标"待实测"；站内跨页链接（外部课程菜单、日历页、B2）均解析 |
| quiz-data.js 语法（node --check）| PASS；正确项位置 1·3·0·2·1·3 |
| B2 重新生成的副作用 | git status 确认仅 `s1/b2-screenshots-recording-website/w3.html` 与课程首页有差异，B2 其余页面字节不变 |

## 待 ShiFu 实测 / 过目 For ShiFu
- 上方"替 ShiFu 决定的事项"23 条，尤其第 1–5（分值、诚实核对满分口径、任务材料与兜底、腾讯行写交互翻译）、第 9（视频计入分钟 + 2 段无简介视频抽查）。
- 11 个 B 站视频的大陆播放实测；5 条工具网址与菜单九门英文课介绍页的大陆连通实测（后者与外部课程菜单的整体实测同一批做即可）。
- TranSmart 若实测不可达：删 `tools/b3/lesson-1` 工具表该行并重跑生成器即可，其余页面无依赖。
- 一致性提示：B2 跟做页与反馈句式库预告"下周 B3 的任务用截图 + 三句话"——B3 已如约实建（任务硬性要求 + 三句话公式），语义一致，无需回改。

## 来源材料 Source material（2026-08-30 核对）
| 来源 | 位置 | 用法 |
|---|---|---|
| 年计划 v2.1 §2 W4 行 · §3a 单元目标 ④ 与翻译工具清单（规则原文逐字引用）· §3b 预算行 · §5 假期规则 | 项目文件夹 | 目标、工具五件、一条规则、120 分钟分配、缓冲周 FAQ |
| 教纲 v7 W4 行 · 《AI 使用规范》"翻译工具不视为生成式 AI"条 · 学术诚信 · 帮助与反馈条款 | 项目文件夹 | 核心问题、AI 界线（页面多处原句引用）、代写处理、求助流程 |
| B1 README"给 B2–B6 构建者的模板说明" + B2 全单元 | `course-site/s1/b1-…` `s1/b2-…` `tools/b2/` | 结构模板；任务式开场、伏笔、页尾口径、占位样式（B2 r2"开课前公布"卡 → 本单元的"待实测"标签）、不复制仪式性作品与半分档 |
| 外部课程菜单（语言含英文的九门课）· 外部课程学习线 v2 触点 1 | `course-site/external-courses.html` 等 | 任务的真实阅读材料与两级兜底；W6 试学 / W7 选课的衔接口径 |
| 校本教材"我的自述"章（英文从考试名称变成工具）| `../校本教材-在线学习/210710 ….docx` | lesson-1 与单元首页情境引入（纯文字转述；Google/YouTube 站名未复用）|
| B2 微课 2 求助姿势 · 打码手艺 | `course-site/s1/b2-…` | 截图隐私要求与讲义"求助的固定姿势"栏逐字对齐 |
| 未找到 | B 站无"平台无关翻译工具入门"与"中学生回译核对"专讲 | 靠文字版 + 回译环 SVG + 跟做陷阱段；脚本备自录 |
