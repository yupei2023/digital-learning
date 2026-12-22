# M2 微课素材与录制脚本 Micro-lesson sources & recording scripts

## 现状 Status（2026-08-30）
三个微课位中两个已嵌入成熟材料，一个只有文字版；下方脚本供教师日后自录替换。所有 B 站 BV 号已于 2026-08-30 通过 `api.bilibili.com/x/web-interface/view` 核实存在；开课前仍需从大陆网络实测播放。
Two of the three micro-lesson slots carry established materials; one is text-only. All BV ids were verified via the Bilibili view API on 2026-08-30; play-test from a mainland connection before launch.

| 微课 | 已嵌入 Embedded now | 来源 Source | 许可依据 Permission basis | 状态 |
|---|---|---|---|---|
| 1 什么是数字化学习 | 吴恩达《MOOC 慕课如何影响个人及社会》（6:59，中文演讲）| B 站 BV1Lx411P7pH，UP 主 PuNaDSmile，果壳网原创 2014 | B 站官方外链播放器嵌入（页面内嵌 + 直达链接），不下载不转存 | 已核实 verified · 待大陆播放实测 |
| 2 利与弊 | 无必看视频；文字版为材料。选看：Lara Boyd《看完这个视频，大脑不再一样》（14:25，中英字幕）| B 站 BV1KP4y1u7nD，UP 主 观人己（TEDxVancouver 转载）| 同上 | 已核实 · 选看 |
| 3 怎样写公开信 | 吴恩达《MOOC（慕课）会取代学校吗？》（4:27，中文问答）| B 站 BV1Lx411P7p3，UP 主 PuNaDSmile，果壳网原创 2014 | 同上 | 已核实 · 待大陆播放实测 |
| 想学更多 | Amishi Jha《如何驯服你的注意力》（18:09，中英字幕）| B 站 BV1ZY4y1M7r6，UP 主 学习漫漫路（TED 转载）| 直达链接，不嵌入 | 已核实 · 选看 |
| 微课 2 选看 | TED-Ed《人们为什么会误传信息》Why people fall for misinformation（5:16，中英字幕）| B 站 BV1dK411K7KU，上传账号已注销（视频仍在线）| B 站官方外链播放器嵌入 + 直达链接 | 已核实 2026-08-30 · 待实测（账号注销，开课前确认仍可播；备选：在 B 站搜同名 TED-Ed 其他转载）|
| 微课 2 选看 | Oakley《实践使记忆永存》1.2.2（6:31，中英字幕，M1 已用）| B 站 BV1nK4y197Pj p6，UP 主 _愚人金_ | 同上 | 已核实（M1 同源）· 待实测 |
| 微课 3 选看 | TED-Ed《5 个提升批判性思维的小方法》（4:30，中英字幕）| B 站 BV1oW411P7ki，UP 主 小天使不想取什么昵称 | 同上 | 已核实 2026-08-30 · 待实测 |

未采用 Rejected（2026-08-30 “相关视频”检索）：可汗 GPT-4 TED（BV1Xa4y137rR，AI 主题，第一学期不用）· TTC《与虚假消息之战》（BV1gJ411H7tu，2 h 14 min，太长）· TED《造谣一张嘴》（BV18V411d7gJ，45 min）· 纪录片《超负荷大脑》（BV1hJ411k7SE，83 min）· Andy Puddicombe 专注 10 分钟（BV1f741127T7，28 min 三段）· 成都七中语文网课实录（BV1vE411C75j，22 min，是课堂实录不是“屏幕改变命运”的报道）· Daphne Koller TED（B 站上只找到她的 ICML 药物发现讲座，非教育主题）；`教学 Instuction/2 What is online learning/` 中的两个 mp4（`What Is ELearning_1080p.mp4`、`What is Online Learning_480p.mp4`）来源不明，不用；同文件夹 `.pptx` 含旧机构标识，不用。

嵌入方式：`player.bilibili.com/player.html?bvid=…&p=1&high_quality=1&danmaku=0&autoplay=0`，关闭弹幕、不自动播放，附直达链接。

## 教师自有素材（可替换）Instructor's own material (for replacement)
- `教学 Instuction/2 What is online learning/What is online learning? (VoiceThread).docx`——2021 年英文讲稿。火箭与泥路故事已改写为单元首页情境引入（中英）；名词梳理与 1987 年电子邮件已写入微课 1 文字版。讲稿中涉及教师就读院校与前任学校的段落未复用（信息控制与隐私规则）。
- `教学 Instuction/段玉佩的一些教学视频/[Chinese]-Introduction-to-Online-Learning.mov`——2021 年自录绪论视频，可剪 ≤ 5 分钟片段上传 B 站替换微课 1 的第三方视频。是否剪用由 ShiFu 决定（README 假定 7）。

---

每段 ≤ 5 分钟，中文讲述、中英字幕；上传 B 站后把嵌入代码填入对应页面的 `.video` 区块。文字版页面（lesson-1…3.html）与脚本内容保持一致。

## 微课 1 · 什么是数字化学习？（≈ 4:30）

【镜头：教师出镜；插入 1987 年电子邮件示意图（自制、无品牌）】

互联网改变了无数的事，其中就包括教育。基于互联网的教育，叫在线教育。在它之前，人们用信函、电视、广播、电话把教育送出校园，那叫远程教育；因为后来主要靠电子设备，又叫 E-learning。今天，手机、平板、AI 工具都成了学习的一部分，"在线"已经装不下了——这门课用一个更大的词：数字化学习，用数字工具和网络进行的一切学习。
1987 年 9 月 14 日，北京一间实验室发出了中国第一封电子邮件，只有一句话：越过长城，走向世界。那年我四岁。比我晚出生十年的孩子，将完全拥抱一种被互联网改变的教育——今天的你就是那个孩子。
读本第 07 章把数字化学习的优势总结成三无：无远弗届，不受空间限制；无时不刻，不受时间束缚；有教无类，跨越认知、种族、信仰和文化的隔阂。我自己就是三无的受益者：一个全职工作的人，在火车上、酒店里、去机场的路上读完了一个学位。
学习有同步和异步两种。同步是大家约好时间一起上线——直播、讨论、答疑；异步是任务提前布置，你在截止前自己选时间——读书、看视频、写作业。本课程是异步的：周一开放，周日前发布，周几学你定。这是自由，也是我当年每个周三心跳加速的原因。
现在去读第 07 章。带着一个问题：我在火车上、酒店里、副驾驶座上学习——是什么让那些时刻是"学习"而不是"刷手机"？把答案记下来，它会出现在你的对策里。

## 微课 2 · 利与弊：它对你的大脑做了什么？（≈ 5:00）

【镜头：屏幕演示"优势 / 风险 / 对策"对照表逐行出现】

读本第 05 章说：大脑是硬件，心智是软件，学习就是给硬件升级软件。但和电脑不一样，人的硬件会被软件改造——你学的东西，会真的改变你的大脑。这个比喻有一处不准：电脑不会因为装了新软件长出新线路，大脑会。这就是可塑性。
然后是小白鼠实验。住在每天重新布置、设施多样的环境里的小白鼠，比住在空盒子里的学得快、错得少，神经突触多百分之二十到二十五。结论：环境越丰富，越聪明。数字化学习的第一项优势就在这里——同一个定律，你可以看十个老师讲。你在给自己的大脑布置一个更丰富的笼子。
可是同一部手机，也是另外四样东西。一，分心与多任务：查一个词，二十分钟后还在看短视频。二，能力错觉：视频讲得越顺，你越觉得懂了，合上却讲不出来。三，来源不可靠：第一条搜索结果不一定对，AI 会一本正经地说错话。四，把工具当拐杖：翻译替你读，搜索替你想，AI 替你写——大脑没开工，学习就没发生。
每一项风险都有一条做得到的对策。注意，对策是一个动作：有时间、有地点、有对象。"学习的四十五分钟里，手机放在另一个房间"是对策；"少玩手机"是口号。量规只认动作。
所以，"学校该不该允许"这个问题，分歧不在工具，而在谁在用、怎么用、在什么条件下用。这就是你的公开信要回答的。

## 微课 3 · 怎样写一封先替对方说话的公开信（≈ 4:00）

【镜头：屏幕演示 A / B 两段文字并排】

大多数人写"该不该"，先说自己的看法，再顺手贬一下对方。这一次反过来：先替对方说话，说到对方也会点头，再轮到你。这不是礼貌，是硬功夫。检验只有一个：把你写的"对方的理由"拿给一个真的持相反意见的人看，他会说"对，我就是这么想的"，还是"你把我说弱了"？
看两段。A："有人觉得手机会让学生分心，我不这么认为。"一句带过，马上推开——对方会说你把他说弱了。B："反对的老师有一个我无法否认的理由：上学期我自己就查一个单词看了二十分钟视频；教室里三十部手机，老师看不到三十块屏幕；读本第 02 章说学习发生在大脑里，大脑不开工，坐在教室也没用。所以禁止是在保护那个条件。我仍然认为应该允许，但只在两个条件下……"B 得四分。
五段：一，我的定义和两个亲身实例，一次真的学会了，一次其实在刷。二，对方最强的理由。三，我的立场与理由——至少一条来自读本概念或亲身经历，可以带条件。四，两优势、两风险、两条动作式对策。五，一句话立场：如果学校只读一句，你希望是哪一句。
三百到五百字。写"我的学校"，不写校名，不写别人的真名。用了 AI，文末写清用了什么、它帮了什么、你没采用什么；没用就写"本文未使用 AI"。去写吧——先写第二段。

---

## 2026-08-31 补入的选看视频 Optional clips added 2026-08-31

全部标为**选看**，不计入该周 120 分钟必做时间——各周预算已排满，改动预算是教学决定，不由本轮代做。All are marked **optional** and stay outside the week's 120 required minutes: the budgets are already full, and moving them is a teaching decision.

| 位置 Where | 素材 Item | 来源 Source | 链接 Link | 许可 / 依据 Licence | 访问状态 Access |
|---|---|---|---|---|---|
| activity-help-or-hinder §选看 | 【TED】警惕过度汲取网络信息 On taking in too much from the internet（5:11，中英字幕） | B 站 UP 主 TED官方英语（2024） | https://www.bilibili.com/video/BV1Pi42127y1 · 嵌入 `player.bilibili.com/player.html?bvid=BV1Pi42127y1&p=1&high_quality=1&danmaku=0&autoplay=0` | B 站官方外链播放器嵌入（页内嵌 + 直达链接），不下载不转存 Bilibili official embed player (in-page + direct link); not downloaded or re-hosted | BV 号 2026-08-31 经 `api.bilibili.com/x/web-interface/view` 核实（code 0）；开课前从大陆网络实测播放 BV id verified via the view API 2026-08-31; play-test from a mainland connection before launch |
| task-1-position-piece §选看 | TED：你的手机，正在蚕食你的生活 Your phone is eating your life（9:31，中英字幕） | B 站 UP 主 TED精选演讲（2019） | https://www.bilibili.com/video/BV1t441187ZD · 嵌入 `player.bilibili.com/player.html?bvid=BV1t441187ZD&p=1&high_quality=1&danmaku=0&autoplay=0` | B 站官方外链播放器嵌入（页内嵌 + 直达链接），不下载不转存 Bilibili official embed player (in-page + direct link); not downloaded or re-hosted | BV 号 2026-08-31 经 `api.bilibili.com/x/web-interface/view` 核实（code 0）；开课前从大陆网络实测播放 BV id verified via the view API 2026-08-31; play-test from a mainland connection before launch |

**待补 To come（2026-08-31）** — 两页留有 `［placeholder］` 视频位：
- `index.html`：三节微课已各有一段吴恩达 MOOC 讲座；单元首页重复其一还是另选，是教学取舍，交 ShiFu。
- `reading.html`：未找到既讲“数字化学习”本义、又足够短、又中英双字幕的片源——中文检索里“数字化”几乎都指向企业数字化转型。

---

## 2026-08-31（第二轮）补入的选看视频 Optional clips added 2026-08-31 (second pass)

同样全部标为**选看**，不计入该周 120 分钟必做时间——各周预算仍精确排满 120 分钟，本轮未动任何一周的必做时长。Also marked **optional** and outside the week's 120 required minutes: every week still totals exactly 120, and this pass moved no required time.

| 位置 Where | 素材 Item | 来源 Source | 链接 Link | 许可 / 依据 Licence | 访问状态 Access |
|---|---|---|---|---|---|
| index.html §选看 | 《在线学习知多少》· 21 世纪的学习方式 Online learning, in brief（3:27） | B 站 UP 主 十一画生_（2019，原创） | https://www.bilibili.com/video/BV1DJ411e7VF · 嵌入 `player.bilibili.com/player.html?bvid=BV1DJ411e7VF&p=1&high_quality=1&danmaku=0&autoplay=0` | B 站官方外链播放器嵌入（页内嵌 + 直达链接），不下载不转存 Bilibili official embed player (in-page + direct link); not downloaded or re-hosted | BV 号 2026-08-31 经 `api.bilibili.com/x/web-interface/view` 核实（code 0）；开课前从大陆网络实测播放 BV id verified via the view API 2026-08-31; play-test from a mainland connection before launch |
| reading.html §选看 | 【神经可塑性】你的大脑一生都在重塑·用进废退 Neuroplasticity: your brain is remodelling itself for life（3:39） | B 站 UP 主 原理X（2026，原创） | https://www.bilibili.com/video/BV1d1DeB7EGU · 嵌入 `player.bilibili.com/player.html?bvid=BV1d1DeB7EGU&p=1&high_quality=1&danmaku=0&autoplay=0` | B 站官方外链播放器嵌入（页内嵌 + 直达链接），不下载不转存 Bilibili official embed player (in-page + direct link); not downloaded or re-hosted | BV 号 2026-08-31 经 `api.bilibili.com/x/web-interface/view` 核实（code 0）；开课前从大陆网络实测播放 BV id verified via the view API 2026-08-31; play-test from a mainland connection before launch |

本轮为这两页选片的理由 Why these two：
- `index.html`：上一轮的问题是“重复微课里的吴恩达讲座还是另选”。本轮另选了一段三分半的科普短片，它一次过完本单元的三个核心问题（是什么 / 为什么 / 利与弊），既不与三节微课重复，也正好是单元首页需要的开场。
- `reading.html`：上一轮只按“数字化学习”检索，撞上了企业数字化转型。本轮换了角度——**本页必读的是第 05 章，而第 05 章讲的是脑科学**（大脑是硬件、心智是软件；丰富环境让小白鼠更聪明；可塑性与态度）。按“大脑可塑性 / 神经可塑性”检索，材料立刻就有了。所选片子把该章缺的那一步机制补上：突触用得多则强、用得少则退。
