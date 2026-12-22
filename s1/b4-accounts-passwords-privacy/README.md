# B4 tiered redesign · 2026-12-22

Current page source: `tools/build-b1-b4-tiered.py` with content in `tools/tiered/b4.py` and `tools/tiered/patches_b.py`. It builds the quest map, three tier pages, rubric and signposts for the old addresses, and updates navigation and wording in the kept lessons. Edit the source, then run it again; do not hand-edit the built pages.

Week 5 · points 3 / +1.5 / +0.5 (Base Camp / Ridge / Summit).
- **Base Camp:** security upgrade record (1.5); self-diagnosis and naming rule (1.5). Order is fixed: learn, rehearse, repair recovery, then change passwords.
- **Ridge (optional):** three reminders for the family.
- **Summit (optional):** sign in a day later, improve one part of the rescue plan.

Each Base Camp half: nothing missing = 1.5, one evidence group missing = 1, two or more = 0.5. Ridge counts from 2 Base Camp points; Summit from 1 Ridge point. Work done under the earlier task is never redone and no score already given goes down.

Everything below describes the earlier single-task version and is kept as history.

---

# B4 账号、密码与隐私 Accounts, Passwords & Privacy

第一学期 W5 · 5 分 · 🚫 **独立**（本单元不使用生成式 AI；密码与验证码不进任何输入框——聊天、翻译、AI 一律不进）· ≤ 120 分钟（年计划 v2.1 §3b 数字基本功行：微课 25 · 跟做 25 + 任务 50 · 日志 20）
Semester 1, W5 · 5 pts · 🚫 **Independent** (no generative AI; passwords and verification codes enter no input box — chat, translation or AI) · ≤ 120 min (Year Plan v2.1 §3b Digital Basics row: micro-lessons 25 · follow-along 25 + task 50 · log 20)

状态 Status 2026-08-30：**r1 —— 无人值守流水线整单元建成，本地提交，未推送。** 原本"待 ShiFu 批准"的每一项都按推荐选项落实，逐条列在下方"替 ShiFu 决定的事项"，请 ShiFu 过目。学生页面无任何裸 `[placeholder]`——未知事实（建站平台的安全开关位置、Bitwarden 等外部连通）一律以"开课信公布 / 待实测"口径呈现（沿 B2 r2 / B3 的样式）；视频的大陆播放待 ShiFu 实测。本次提交同时把 B3 第 4 周页尾链接改为直链本单元（了结 B3 README 决定 19 的"即将上线"口径），并在课程首页加了 B4 一行。
Built in full (r1) in the unattended pipeline and committed locally, not pushed. Every would-be "pending ShiFu" item took the recommended option; each is listed under "Decisions made on ShiFu's behalf" below. No raw `[placeholder]` on any student page — genuinely unknown facts (the builder's security-switch locations, Bitwarden's reachability) carry the "announced in the welcome letter / to verify" treatment established by B2 r2 and B3. This commit also flips B3's Week-4 footer link to point here and adds the B4 line on the course home.

状态 Status 2026-08-30 **r2**：据 _tongxue 首测（L1–L4 · V1 · W1–W2）与 _jonassen 评估（J1–J4）完成修订——救援通道死循环的纸上出口（L1，P1）、讲义《账号安全卡》链接补齐（L3）、打码 SVG 竖排手机版 + 锚点直链（V1/W1）、纸本"安全处"共享房间句（L2）、微课 2 计时口径校正（6:15 只计前 3 分钟）、J1 开放判断句与清单 ③ 选写后缀（步骤分钟 5→4、8→9，总 120 不变）、J2「这把锁防的是谁」、J3「写真话」句（与 B2 有意呼应，闭 B2 评审问题 2、为 M9 铺垫）、J4「把不可逆改造成可逆」。逐条处理见 `feedback/s1-b4-accounts-passwords-privacy_xiaobai-response_2026-08-30.md`；新代决定 26–34 见下。Revised per the first student test (L1–L4, V1, W1–W2) and the curriculum review (J1–J4); finding-by-finding notes in the response file, new decisions 26–34 below. 仅 B4 模块文件有改动；课程首页与其他模块未动。

状态 Status 2026-08-31（r3 · 站点视觉评审 J1 落地）：**四角威胁图接进计分任务**。硬性要求第 3 条改为「一句自我诊断 + 三行安全清单」——先照四角图写一句「这四个对手，我这周挡住了哪几个？还有哪一个没挡，为什么？」，再写三行。这句话**替换**了 r2 决定 28 的“清单第 ③ 行选写后缀”，后者的内容（一处拿不准、最后决定保留或清空的格子和理由）并入第 ③ 行本身，任务第 5 步的指向同步改写——所以**不增加分钟**（步骤仍 4/8/12/10/9/7 = 50，总 120）。同步改动：目标 ①（index 与 w5 §1）、w5 §5 任务卡、自评 w5c8、量规第 ① 行（目标格 + 达标 + 发展中三处：诊断“点到名”才算达标，“有一个我还没挡”如实写出与“四个全挡住”同分）、任务页元标签与评分节；figure 加锚点 `#threat-map-figure`。微课 1 的天平图与微课 4 的门图**保留为插图**：天平要判的是学习者自己的密码，而密码在任何发布物里都不许出现，无法作为任务器具；门图的三问已由任务第 5 步逐字带进流程，同页真正被任务征用的是打码图（`#redaction-figure`，r2 已接）。**目标与量规措辞归 ShiFu 复核（_jonassen 亦标“谁决定：ShiFu”）。**

核心问题 Essential question（教纲 v7 W5 行）：我的账号安全吗？Are my accounts safe?

**本单元的特别之处 What makes B4 different**：这是数字基本功里第一个**动作带不可逆脾气**的周——密码改急了会把自己锁在门外，验证码给错一次收不回。因此按 B1 模板说明走**微课前置 + 彩排式跟做**，并把理由向学生言明（w5 §0 专节："本周为什么不先动手"，与 B2/B3 的任务式开场形成有意的对照）；任务的步骤顺序也立了硬规矩：**救援通道第一，换锁第二**（恢复方式确认能用之前不动密码），配"忘了新密码怎么办"救援卡与临时抄写规则。本单元同时承接两条既有线：B2 评估 J2 深化线——「能定位到真实的我吗」扩展为**发出之前的三问**（暴露了什么 · 谁能看到 · 拼起来能否定位），管住表单、资料页与截图；B1 命名规则线——"课程-周-内容-化名"如约扩展到整个文件世界。打码截图当证据，用的正是 B2 的标注手艺：**打码就是标注**。The first Digital Basics week whose actions carry an irreversible streak — hence micro-lessons-first with a rehearsal follow-along, the reason stated to students (w5 §0), and a hard task ordering: rescue channel before new locks. Two established threads land here: B2 review J2's generative privacy test grows into the three questions, and B1's file-naming rule extends, as promised, to the whole file world. Redaction IS annotation — B2's craft doing this week's evidence work.

单元目标（= 量规评分行）Module objectives (= rubric rows)：
① 为课程账号（邮箱、建站平台）完成安全设置——强而唯一的密码、两步验证或登录保护、隐私设置检查——并发布"安全升级报告"：一张已打码的设置状态截图（绝不含密码本身）+ 三行安全清单（换了什么 · 开了什么 · 查了什么，不写具体密码）；链接登记（公开学习者：链接存进自己的邮箱）；
② 写出"文件命名规则卡"：在"课程-周-内容-化名"基础上扩展的一句规则 + 两个真实文件的改名示例（改前 → 改后）+ 一行"它们住在哪"，放进本周报告；
③（不计分 · 完成 ✓）"安全彩排"跟做三幕：一次性例子练密码短语、六张老说法分检卡、救援通道与救援卡先备好；全程不动真账号，成果留在学生自己设备与家里。

另有不进量规的知识点（泄露与撞库、永不外传清单、密码管理器的几条路），由不计分的自测题显式承接——页面注明"自测题帮你检查，不计分"（沿 B1 r2 · 评估 J2 的口径）。

English parallel: ① Complete the security setup on the course accounts and publish the security upgrade report (redacted status screenshot + three-line checklist), link registered; ② the file-naming rule card (rule + two real renames + where they live); ③ (ungraded ✓) the three-act security rehearsal.

目标来源 Where these come from：年计划 v2.1 §2 W5 行（强密码、密码管理、两步验证、隐私设置、不该给的信息；文件命名与云端整理；任务：为课程账号完成安全设置并附隐去敏感信息的截图）+ §3a 单元目标 ⑤ + 教纲 v7 W5 行（核心问题与任务原文）+ 教纲"学习礼仪"第 3、5 条与"个人网站·隐私"四条（永不外传清单与隐私口径逐字对齐）+ **B2 r2 决定 25 / 评估 J2**（隐私判断深化线，按设计推迟到本周）+ **B1 README 决定 5 与"给 B2–B6 构建者的模板说明"**：命名规则扩展如约兑现；不可逆动作 → 微课前置且理由言明；照抄彩排模式、"访客的眼睛"、"得体补救也是内容"、向后一周伏笔；不复制仪式性第二作品与半分档。

分值分配 Points：① 3（3·2·1·0）· ② 2（2·1·0·0）= 5；③ 不计分（完成 ✓）。① 分高，因为账号安全设置是年计划写明的本周交付；② 单列成行，因为"文件命名与云端整理"是年计划 W5 行的第二主题，且 B1 预告过、值得一个可检查的位置。

---

## 替 ShiFu 决定的事项 Decisions made on ShiFu's behalf — please review

流水线规则：每个待批准项取推荐选项。每一条都可以推翻；推翻后改 `tools/b4/` 里的片段并重跑 `python3 tools/build_b4.py` 即可。

1. **三条目标与 3 + 2 分值**：见上。安全升级 3 分、命名规则卡 2 分——命名单列成行的理由同上；若 ShiFu 认为命名占比过重，可改 4+1 或并入 ① 行（改量规与任务页两处片段）。
2. **第 ② 行不设半分档**（B1 模板说明明写半分档不要照抄）：2·1·0·0——"尚未达标"（报告在而无规则卡）与"证据不足"（没有报告）同 0 分不同措辞（沿 B2/B3 做法）。
3. **两条诚实通道写进量规**（沿 B3 决定 3 的口径）：(a) "平台没有两步验证 / 开关确实找不到"，如实写明在哪里找过 → ① 行满分——搜索本身就是证据，否则等于逼学生编造"已开启"；(b) 命名规则措辞不必照抄课程模板，能回答"是什么 · 何时 · 谁的"即达标。两条同时进任务页、FAQ、量规、评分表与句式库。**最终措辞归 ShiFu。**
4. **微课前置 + 彩排式跟做，理由向学生言明**：w5 §0 专节说明为何与 B2/B3 的"先动手"相反（不可逆），并援引 B1 的测试邮件彩排作先例——B1 模板说明"逐周说明理由"的执行。
5. **救援通道第一，换锁第二**：任务硬性顺序（第 2 步未完不进第 3 步）；跟做第三幕先在演习场备好"救援卡"（卡上不写密码本身）与**临时抄写规则**（新密码头两周可抄纸上放家里固定安全处，熟练后销毁；不贴屏幕、不夹出门的本子、不拍照）。"锁在门外"写成任务 FAQ 第一条：不扣分、按恢复路径走、处理事故本身就是本周教学内容。
6. **密码方针取现行主流指南**：长度胜过复杂（密码短语四步，12 位及格 16 位安心）、不强制定期换、"可能泄露了"才换。页面不点具体机构名，写"近年各国网络安全机构的指南"——中学生页面不宜堆缩写；示例密码明示"印在公开网页上的不能真用"。**教学内容归 ShiFu。**
7. **密码保管路线推荐**（研究结论，请 ShiFu 重点过目）：默认 = 密码短语记脑子 + 家里纸本留底（纸本被诚实正名：防网络不防身边，故立"不出家门"三禁）；自己的带锁设备可用浏览器自带管理（共用家庭电脑明令"不保存"）；进阶 = KeePassXC（离线、开源免费、无需任何账号、无手机号；代价如实写明：主密码忘了无人能救、同步自己动手）；Bitwarden 免费、仅邮箱注册，但官网大陆连通未实测 → **"如果打得开再用"（DeepL 待遇）**，任务任何一步不依赖它。不推荐任何付费产品；**本周任务不要求安装任何软件**。永不放：聊天记录、云文档、备忘录明文、陌生"测强度"网站。
8. **两步验证无合适视频**：B 站检索到的均为游戏外服、苹果账号等单平台教程，或"如何关闭验证"的反向内容——全部未选（media/scripts.md 记了刻意不用清单）。第二道门靠微课 3 文字版 +"开关的各种名字"寻找指引 + 任务第 4 步；自录脚本已备（沿 B3"未找到"模式）。
9. **视频与分钟**：五段计入相应分钟（微课 3:05 / 6:15 / 2:41 / 2:50 + 跟做 2:15）；首页密码科普（5:00）与任务页文件夹整理（5:21）选看不计。共 11 个 B 站条目，全部经 view API 核实（2026-08-30，code 0、公开、单 P）；其中 3 个无简介，内容**待 ShiFu 抽查**（scripts.md 已标）。微课 2 用柴知道 6:15——是全网最扎实的泄露链条科普，值 8 分钟微课位。**未选用**：破解演示、自建服务器（Vaultwarden/Docker）、关闭验证教程、以 AI 为主题的安全视频（第一学期不收 AI 主题资源）。
10. **一张自绘 SVG**：微课 4"安全截图该遮什么"——虚构的账号安全中心界面，绿框留证据（"已开启"状态行）、红块遮隐私（邮箱、手机号、二维码、恢复代码），并注明"密码本身连打码的截图都不进"。打码分寸是流程判断，图比文字承载得好；沿既有 SVG 规范（内联、无品牌、双语标签、role="img" 双语替代文字），已记入 media/alt-text.md。
11. **三问的定稿措辞**（B2 J2 深化线的落地）：① 这一格暴露了什么（选填默认留空）② 谁能看到它（一个人 ≠ 一家公司的服务器 ≠ 全世界；粘进网页框收不回——B3"不粘贴个人信息"的原因在此兑现）③ 和已公开的一切拼起来能否定位到真实的我（碎片拼图）。教的是判断不是清规——微课 4 结尾明写"三问不是不发，是把决定权交回判断"。**判断力教学的口径归 ShiFu。**
12. **永不外传清单内容**：密码（好友同学也不给）· 验证码（**真客服永远不要它**——放最前、讲最重）· 身份证号 · 家庭住址 · 学校全名 · 正脸照片 · 他人的个人信息（礼仪第 3 条原话）。附"短信链接不点、自己开正门查"的钓鱼基本功（w5 FAQ + 讲义）。
13. **命名规则扩展 = "用途-时间-内容-谁"**：B1"课程-周-内容-化名"的推广而非另起炉灶（指令要求"build on it, don't reinvent"）；配"桌面是门厅不是家"“一门课一个家、云端同构"两条口径。教学位置放**任务页教学卡**而非第五段微课——B1 已给前置知识，25 分钟微课预算容不下第五段，且规则卡本就是任务交付的一半。
14. **真实密码露出 = 安全事故，不是扣分项**：量规规范要求、评分表、句式库三处同一流程——当天提醒、立即换掉该密码、重新发布；"发布过的密码等于没有密码"。普通漏遮照旧提醒改正不扣分。
15. **导师边界新增一条硬规矩**：导师永远不索要、不保管、不"帮忙记"学生的任何密码、验证码、恢复代码；排障只看打码截图——这条边界本身与本周教学内容（真客服不要验证码）互为印证，评分表已写明。
16. **"没找到两步验证"的数据回路**（仿 B3"打不开"回路）：学生清单第 ② 行的诚实记录由导师按平台类型汇总，周日报教师——建站平台的安全开关位置要写进开课信。`mentor/welcome-letter-spec.md` 已新增第 10 项（建站平台的修改密码入口与两步验证开关位置）与开课前实测清单第 3 项（选定平台上真跑一遍）。
17. **手机号 FAQ 的口径**："不要手机号"管注册新工具（不变）；**已有账号**绑手机开两步验证属平台安全功能，绑不绑由学生与家长商量（用三问第 ② 问），不想绑可选邮箱验证或如实记录——两全其美，避免两条课程原则打架。**政策口径归 ShiFu。**
18. **家长角色**：陪同设置明确"完全欢迎、不算代做"（评分表同口径）；"家长要不要保管一份密码"定为**家庭自己的决定**，课程只坚持"密码不进网络"（w5 FAQ；数码护照一文"交流与信任"的精神，未使用"数码护照"名称——它是 S2 M9 的正式材料，不提前剧透）；want-more 两条家庭行动：全家密码体检、验证码家规。
19. **报告落点 = 作品集页**（沿 B3 决定 30 的"三个房间"分工）：新条目或新建页均可；日志页照常一周一条三行日志。
20. **跟做第二幕的分检卡用 details/summary 静态卡**：先自判再点开对答案，六张卡覆盖六个迷思（含指令点名的"从没告诉过人就不会泄露"老观念）——不新写 JS、不动共享 assets（须 ShiFu 批准的范围），可及性也更好。
21. **缓冲周 FAQ**：国庆周通常落在 W3–W5 之间（年计划 §5），w5 FAQ 照 B2/B3 口径加"赶上长假"条，只指日历页、不写日期。
22. **向后伏笔**：B5（日志第 3 行"我最近想查清楚的一个问题" + 导师句式库结束语）；本周装好的锁正是 W6 注册外部课程平台时要用的手艺（强密码 + 邮箱注册），由 B5/B6 建设者接。向前回收：B1 命名规则预告兑现、B2 打码手艺与 no-index 开关复查、B3"能不给就不给"与"不粘贴个人信息"的原因兑现。
23. **页尾链接口径**：w5 页尾按惯例写"回到课程首页（B5 · 第 6 周即将上线）"；B3 w4 页尾同步改为直链本单元 w5（源片段 `tools/b3/w4.html` 已改、B3 重新生成，git 确认仅 w4.html 有差异）。课程首页在 B3 行后加 B4 一行——本次提交仅有的两处模块外改动。
24. **情境引入与 reading.html**：单元首页转述教师《数码护照，你值得拥有》的"陌生国度 / 安全第一"意象（纯文字转述，未用家长视角内容）；无 reading.html（蓝图 §13 未给 B 周读本映射，沿 B1–B3 决定）。自测 6 题正确项位置 2·0·3·1·0·2，分散无规律。
25. **命名**：文件夹 `b4-accounts-passwords-privacy`；页面 lesson-1-length-beats-complexity / lesson-2-one-key-many-doors / lesson-3-where-passwords-live / lesson-4-three-questions-before-posting / activity-security-rehearsal / task-1-secure-your-accounts；讲义 account-security-card。

以下 26–34 为 r2（学生测试 + 课程评估修订轮）新增：

26. **救援通道的例外出口（L1 · _tongxue P1）**：账号没有任何可用恢复方式、能补的又只有绑手机号时（邮箱账号自己常如此——它是别的账号的总后台，自己的后台却可能是空的），"临时抄写规则"升格为课程认可的救援通道——**改之前**先把现密码按纸上规矩抄好（家里固定安全处、不出门、不拍照），新密码顺利登录两次后销毁，清单第 ① 行如实记录。任务第 2 步硬门槛下明写此出口；跟做第三幕安抚句、w5 FAQ 第 4 条（解开"验证发到邮箱"对邮箱自身的圈）、自评 w5c3、导师评分表与句式库同口径。**措辞归 ShiFu。** 同时回答 _tongxue 问题 1：课程不推、也不要求学生为此绑手机号；绑与否仍是家庭决定（决定 17 不变），不绑也有出口。
27. **微课 2 计时口径校正（_tongxue 算术备注）**：6:15 只计前 3 分钟——kicker、"先看一段"标题、视频说明三处写明"看到 3:00 可停，其余属选看不计入"，文字版"看完记住三件事"承接要点；四块预算 25/25/50/20 未动。**微课 1 的同款张力（5 分钟含 3:05）本轮未动，留 ShiFu 定**（其文字版更短，勉强立得住）。
28. **J1 落地**：任务第 5 步加开放判断句（拿不准的一格用三问做一次自己的决定并写进证据）+ 清单第 ③ 行选写后缀（"一处我拿不准、最后决定保留或清空的格子，和我的理由"——不进等级）；步骤分钟重排：第 1 步 5→4、第 5 步 8→9，任务 50、总 120 不变；句式库新增接住选写行的专句。**隐私判断教学口径归 ShiFu（呼应决定 11）。**
29. **J2 落地**：微课 3 四种"家"表前加统领之问「**这把锁防的是谁？**」，四类对手各点一次名（猜密码的程序 · 网站那头的失窃 · 来电要验证码的骗子 · 身边拿得到设备的人）；救援卡一行补"为什么是这个家"半句。**归 ShiFu。**
30. **J3 落地**：lesson-4 三问结尾落「追不到真人的页面，才敢写真话——隐私护的不只是安全，还有你日志里的诚实」，与 B2 lesson-4 已有的同一句话**有意呼应**（页面明写"第 3 周你读过这句话，本周它有了完整的理由"——设计的回收，不是重复失误）。此关 B2 评审问题 2；M9（数字足迹）由此接。**归 ShiFu。**
31. **J4 落地**：任务页"保命的一条"末尾点破「**先修后路，就是把"不可逆"改造成"可逆"**——今后任何大改动之前，先给自己留一条回头路」。**元原则口径归 ShiFu。**
32. **讲义链接补齐（L3）**：微课 2 的承诺句、任务页（评分节前的选做提示）、want-more"读"各加《账号安全卡》直链；讲义定位为**选读参考**、不进任务硬性流程——回答 _tongxue 问题 2（若 ShiFu 想让它进第三幕"写救援卡"流程，改 tools/b4 两处片段重跑生成器即可）。
33. **打码 SVG 改竖排手机版（V1/W1）**：视窗 640×420 → 420×572，判定标签从行内 11px 改为独立成行的 15px 粗体（390px 宽下约 12.7px，双语均可读，无需横屏）；figure 加锚点 `#redaction-figure`；任务硬性要求、任务第 6 步、w5 §5 任务卡、w5 FAQ 共四处"照微课 4 的图"改直达链接。
34. **小修集**：纸本"安全处"补共享房间一句——标准是"不被随手看到"，不是保险箱（L2）；任务第 1 步补"现密码在家长手里的账号先约时间"半句（L4）；**W2（quiz/checklist 无 noscript 提示）不改**——共享组件，动 `assets/` 须 ShiFu 批准，沿 B1–B3 口径待全站统一处理。

---

## 一周地图 The week's map

| 周 | 主题 | 学习者做什么 | 计分 |
|---|---|---|---|
| W5 | 先彩排，再换锁 | §0 为什么本周不先动手 → 微课 1 长度胜过复杂 → 微课 2 一把钥匙别开所有门 → 微课 3 密码放哪里与第二道门 → 微课 4 发出之前的三问 → 跟做"安全彩排"（密码短语 + 分检卡 + 救援通道）→ **任务：救援先行 → 换密码 → 两步验证 → 隐私巡查 → 打码截图 + 三行清单 + 命名规则卡，发布登记** → 自测 6 题 → 三行日志 | ① + ② = 5 分；③ ✓ |

## 网页材料 Materials（18 项 · 全部已建 all built）

### A · 学习者页面（`course-site/s1/b4-accounts-passwords-privacy/`，由 `tools/build_b4.py` 从 `tools/b4/*.html` 生成）
| # | 文件 | 材料 | 视频（微课/跟做页计入分钟，其余选看；均经 API 核实）|
|---|---|---|---|
| 1 | `index.html` | 单元首页："陌生国度"引入 → 核心问题 → 三条目标 → 一周地图 → 预计用时 → AI 标注（#ai，密码不进任何输入框）→ 进度条 → 怎么开始 | 密码科普 BV1mS4y1S7xv（5:00，选看）|
| 2 | `w5.html` | 第 5 周，十段 + §0"本周为什么不先动手"（不可逆 → 微课前置，理由言明）| 漫话安全密码篇 BV1BF411s7GX（3:05，微课 1 同段）|
| 3 | `lesson-1-length-beats-complexity.html` | 程序猜密码 + 密码短语四步 + 示例密码不能真用 + 两个老说法澄清表 | BV1BF411s7GX（3:05）|
| 4 | `lesson-2-one-key-many-doors.html` | 泄露与撞库 + 三个要点（不怪你 / 邮箱第一 / 泄露响应三步）+ 永不外传清单 | 柴知道 BV1hE411G7BL（6:15）|
| 5 | `lesson-3-where-passwords-live.html` | 四种"家"对照表（脑子 / 纸本 / 浏览器 / 管理器，代价诚实版）+ 课程推荐 + 第二道门（两步验证概念与开关寻找）| BV1mNE965E1J（2:41）|
| 6 | `lesson-4-three-questions-before-posting.html` | 三问判断（J2 深化）+ 隐私设置巡查 + 自绘"截图该遮什么"SVG（红遮绿留）| 数据泄露篇 BV1tf4y1X7Jo（2:50）|
| 7 | `activity-security-rehearsal.html` | 彩排三幕：一次性密码短语（8）→ 六张分检卡（9）→ 救援通道与救援卡（8）；全程不动真账号 | BV18S4y1Y7BR（2:15）|
| 8 | `task-1-secure-your-accounts.html` | 硬性要求 · 救援先行铁律 · 六步 · 命名规则卡教学 · 评分摘要 · FAQ（锁门 / 无开关 / 全遮 / 共用电脑 / 密码进报告 / 公开学习者）| BV1NX4y1T7dt（5:21，选看）|
| 9 | `rubric.html` | ① ② 计分行四级 + ③ 完成行 · 规范要求（隐私 + 密码事故流程 + 独立界线）· 合成 | — |
| 10 | `quiz.html` + `quiz-data.js` | 6 题情境题（强密码 / 泄露响应 / 验证码骗局 / 打码分寸 / 表单三问 / 文件命名）；正确项 2·0·3·1·0·2 | — |
| 11 | `want-more.html` | 读 1（带三问重读课程隐私礼仪节）· 看 4 · 做 4（家庭密码体检 / 验证码家规 / 清旧账号 / 改名十连）；全部选做；无 AI 主题 | — |
| 12 | `media/handouts/account-security-card.html` | 双语可打印讲义"账号安全卡"（密码短语 / 一号一钥 / 四种家 / 第二道门 / 三问 / 永不外传 / 救援卡 / 文件命名 + 求助姿势）| — |

### B · 媒体（`media/`）
| # | 文件 | 材料 |
|---|---|---|
| 13 | `media/scripts.md` | 素材来源表（11 个 B 站条目 + 数码护照文转述 + 教纲清单 + 自绘 SVG + 讲义；许可依据、访问状态）+ 四段微课录制脚本 + 刻意不用清单（游戏/苹果单平台 2FA、关闭验证教程、自建服务器、破解演示、AI 框架）+ "未找到"记录（通用 2FA 专讲、隐私巡查通识）|
| 14 | `media/alt-text.md` · `media/captions/README.md` | SVG 与各表格的替代文字清单；字幕说明 |

### C · 导师材料（不入公开仓库：`../mentor/s1-b4-accounts-passwords-privacy/`，与 M0–B3 同一做法）
| # | 文件 | 材料 |
|---|---|---|
| 15 | `scoring-sheet.md` | 本周特别之处（评动作与诚实、导师永不知道学生密码、密码事故流程、"无开关"数据回路）；登记表列；分值；隐私与安全检查；常见情形；回信四要素；每周流程；边界 |
| 16 | `feedback-bank.md` | 引用式开头 + 隐私与事故句式（含真实密码露出的当天信）+ ①② 行各级句式（含两条诚实通道的满分句）+ 期待下周的结尾 |

### 共享组件（仓库级）
- `assets/site.css` · `lang.js` · `checklist.js` · `quiz.js` · `progress.js`——B4 只复用，未改。
- 生成器 `tools/build_b4.py`（项目级 `tools/`，不在公开仓库）：复制 build_b3.py 结构，NAV 四项（单元首页 · 第 5 周 · 量规 · 自测）。改内容改 `tools/b4/` 片段，重跑 `python3 tools/build_b4.py`。
- 模块外改动仅两处：课程首页 `index.html` 加 B4 一行；B3 `w4.html` 页尾改直链（源片段同步改，B3 重新生成后 git 确认仅此一页有差异）。项目级另改 `mentor/welcome-letter-spec.md`（第 10 项 + 实测清单第 3 项，不在公开仓库）。

---

## 单元时间预算 Time budget（§3b 数字基本功行：微课 25 · 跟做 25 + 任务 50 · 日志 20）

| 微课 25 | 跟做 25 | 任务 50 | 反思/日志 20 |
|---|---|---|---|
| 长度胜过复杂 5 · 一把钥匙 8 · 密码放哪里 6 · 三问 6 | 密码短语 8 · 分检卡 9 · 救援通道 8 | 列清单 4 · 修救援 8 · 换密码 12 · 第二道门 10 · 隐私巡查 9 · 取证发布 7 | 自测题（第 6 节）5 · 三行日志 15 |

诚实的估计：设置菜单里找开关常超表内时间（页面明说不是学生的错）；改密码别放深夜（建议节奏注明理由）。选做不计入：首页密码科普（5:00）、任务页文件夹整理（5:21）、want-more 全部。

## 检查结果 Checks（r1 · 2026-08-30）

| 检查 | 结果 |
|---|---|
| `tools/parity_check.py`（11 页 + 1 讲义 + B3 w4 + 课程首页，含 SVG 双语标签）| PASS · 14 文件 · 0 issues |
| `tools/site_checks.py`（链接锚点 · 禁用词 · 页脚 · 分钟 · 无头 Chrome 双语 console · 390px 双语无溢出）| PASS · 14/14 页（首轮任务页 390px 英文溢出 1 处——meta 标签缩短后复验通过）|
| 必做分钟 = 120（w5 时间表逐项：25+25+50+20；items 合计 120 · printed 120）| PASS |
| 禁用词扫描（S1 清单：模块 + media + mentor/s1-b4 + tools/b4）| PASS · 0 命中 |
| 页脚措辞 · "free" 不在页脚 | PASS |
| checklist.js / quiz.js / progress.js 行为（无头 Chrome 双语加载无 console 错误；自测 6 题、自评清单 10 项、进度条均渲染）| PASS |
| B 站 BV 号 API 核实（浏览器 UA + Referer，view API）| 11 个条目均 code 0、公开、单 P（2026-08-30）；**大陆播放待 ShiFu 实测**；3 个无简介待抽查 |
| 非 B 站外链 | 0 条（工具只写名称不给外链，避免新增待实测面；Bitwarden 官网连通在 scripts.md 记"待实测"）；站内跨页链接（日历页、M0 课程说明、B3）均解析 |
| quiz-data.js 语法（node --check）| PASS；正确项位置 2·0·3·1·0·2 |
| B3 重新生成的副作用 | git status 确认仅 `s1/b3-translation-reading-tools/w4.html` 与课程首页有差异，B3 其余页面字节不变 |

## 检查结果 Checks（r2 · 2026-08-30）

| 检查 | 结果 |
|---|---|
| `python3 tools/build_b4.py` 重新生成 | PASS · 11 页 + 1 讲义全部重建；git 确认仅 B4 模块文件有差异，模块外零改动（课程首页未动）|
| `tools/parity_check.py`（11 页 + 讲义，含新竖排 SVG 的双语标签）| PASS · 12 文件 · 0 issues |
| `tools/site_checks.py`（链接锚点——含 #redaction-figure 四处直链与讲义三处直链 · S1 禁用词 · 页脚（无 "free"）· 分钟合计 · 无头 Chrome 双语 console · 390px 双语无溢出）| PASS · 12/12 页 |
| 分钟算术 | 任务列 4+8+12+10+9+7 = 50；微课 25 · 跟做 25 · 任务 50 · 日志 20 = 120 不变（微课 2 页内计时口径 3 分钟视频 + 5 分钟文字）|
| quiz-data.js · 共享 assets | 均未改动 |

## 待 ShiFu 实测 / 过目 For ShiFu
- 上方"替 ShiFu 决定的事项"25 条，尤其第 3（诚实通道措辞）、第 6–7（密码方针与保管路线推荐——这是本单元最核心的教学立场）、第 9（视频计入分钟 + 3 段无简介抽查）、第 17（手机号政策口径）。
- 11 个 B 站视频的大陆播放实测。
- 选定建站平台后：安全开关核验（welcome-letter-spec 实测清单第 3 项）→ 结果写进开课信第 10 项；若平台无两步验证，学生页面无需改动（诚实通道已兜住）。
- Bitwarden 大陆连通实测：若打得开，微课 3 与 want-more 无需改；若确认打不开，可把微课 3 表中该行删去（改 `tools/b4/lesson-3` 片段重跑生成器），其余页面无依赖。

## 来源材料 Source material（2026-08-30 核对）
| 来源 | 位置 | 用法 |
|---|---|---|
| 年计划 v2.1 §2 W5 行 · §3a 单元目标 ⑤ · §3b 预算行 · §5 假期规则 | 项目文件夹 | 目标、六个主题、120 分钟分配、缓冲周 FAQ |
| 教纲 v7 W5 行 · 学习礼仪第 3、5 条 · 个人网站隐私四条 · 设备要求（邮箱、建站账号）· 家庭参与 | 项目文件夹 | 核心问题、永不外传清单、隐私口径、课程账号清单、家长角色 |
| B1 README 决定 5 +"给 B2–B6 构建者的模板说明" | `course-site/s1/b1-…` | 命名规则扩展；微课前置理由言明；彩排、补救、伏笔诸惯例 |
| B2 r2 全单元 + 评估 J2 | `course-site/s1/b2-…` | 三问的出发点（"能定位到真实的我吗"）、打码手艺、no-index 开关、"开课前公布"卡样式 |
| B3 全单元 | `course-site/s1/b3-…` `tools/b3/` | 结构模板；"待实测"标签、诚实通道口径、数据回路、页尾直链惯例 |
| 教师《数码护照，你值得拥有》 | `../家长/210613 …/数码护照，你值得拥有.docx` | 单元首页"陌生国度 / 安全第一"情境引入（纯文字转述；未用"数码护照"名称与家长视角内容，避免 M9 剧透）|
| M0 lesson-4"准备账号" | `course-site/s1/m0-orientation/` | 课程账号从 W1 接手（该页已预告"第 5 周教安全设置"，本单元如约兑现）|
| 未找到 | B 站无平台通用的中学生"两步验证"与"隐私巡查"专讲 | 靠文字版 + 寻找指引 + 自绘 SVG；脚本备自录 |
