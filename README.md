# OrgSim · 组织模拟研究工作台

**0.10.0**　·　[下载完整软件与源码 ZIP](orgsim-v0.10.0.zip)　·　[八语手册](#manuals)　·　[语言包扩展](LANGUAGES.md)　·　[English](#english)

OrgSim 用来研究组织里的信息传递、责任分配与实际合作。人或独立 Agent 各自扮演一个人，只能依据获准查看的材料和个人经历行动。程序维护时间、档案、资源、送达与行动回执，角色自行决定怎样回应。

随附的**河湾市**是以中国地级市为原型的虚构教学案例。可沿用这个案例，或从空白组织、博物馆、企业、跨机构协作网络开始。首轮研究材料保留原文，包含历史角色的个人视角。请勿把完整应用或研究档案发给盲态参与者。

![河湾市案例的两份排期与实际出发记录](orgsim-case.png)

## 三分钟查看一个案例

1. 打开 [orgsim-v0.10.0.zip](orgsim-v0.10.0.zip)，点 **Download raw file**，将整个压缩包解压到新目录。若下载了仓库的 **Code → Download ZIP**，还要解压其中的版本包。
2. 双击解压目录内的 **OrgSim.html**。无需安装或联网。点击首页 **河湾市 · 首轮案例**。
3. 在「案例导读」查看乙县 11 月 9 日和 16 日。市局给省厅的版本 `BM247` 与市办给县里的 `BM249` 有何不同？点击实际出发栏的 `BJ016`，核对 Y1 的出勤日期。
4. 在「人物历程」选 **02 → B → 第 6 窗**。并排读当时可见的材料和实际答复。再查第 5 窗，判断一份后来送达的说明是否可能影响先前的报告。
5. 点「导出报告」取得本地 HTML。想修改组织时，复制 A 或 B 的开场配置，另存 JSON。该操作不会把历史答复带进新场次。

![研究者按人物和窗口核对当时的输入与答复](orgsim-person.png)

### 如何理解这组记录

|范围|首轮存档|
|---|---|
|场景|86 个组织单位、30 个地点、25 人、8 项资源、17 份初始档案、3 个预置事件|
|过程|8 个办公窗口、183 组个人输入与行动答复、2,120 条事件|
|轨迹 A|分别负责，89 份行动答复、23 项作业、26 项待核|
|轨迹 B|共同负责，94 份行动答复、25 项作业、48 项待核|

两组的表态可见范围也有变化，每种配置只观察了一次。可以追踪计划如何修订、谁先得到消息、什么行动有回执。**这些记录不足以单独识别责任制的因果效应。** 回执本身也不足以证明质量合格或报告已签发。

<a id="manuals"></a>
## 两套手册 · Manuals

可在 GitHub 直接阅读下表的 Markdown。两套各十章。也可以下载 [离线手册中心](Manuals.html) 后用浏览器打开，搜索章节、切换语言、复制示例、打印或下载。完整软件包中的 `Human.html` 和 `Agent.html` 可单独打开。

| 语言 · Language | 研究者与参与者 · People | Agent 与主持 · Agents |
|---|---|---|
| 中文 | [人类用户手册](human.zh.md) | [Agent 手册](agent.zh.md) |
| English | [Human user guide](human.en.md) | [Agent guide](agent.en.md) |
| 日本語 | [利用者ガイド](human.ja.md) | [エージェントガイド](agent.ja.md) |
| Español | [Guía de uso](human.es.md) | [Guía del agente](agent.es.md) |
| Français | [Manuel utilisateur](human.fr.md) | [Manuel de l’agent](agent.fr.md) |
| Deutsch | [Benutzerhandbuch](human.de.md) | [Handbuch für Agenten](agent.de.md) |
| Русский | [Руководство пользователя](human.ru.md) | [Руководство агента](agent.ru.md) |
| العربية | [دليل المستخدم](human.ar.md) | [دليل الوكيل](agent.ar.md) |

- **研究者与参与者**可从第 02 章的案例练习开始，再学习真实材料导入、组织建模、软硬条件、职业经历、责任安排、时间与执行核证。盲态参与者请跳过案例和研究者预览，由主持人单独提供第 08 章的必要说明。
- **Agent 与主持**先看第 01 章中的分工。第 04 至 07 章说明输入校验、答复格式、调阅、预约与回执。主持人按需提取章节，分别交给相应会话。请勿共享其他席位的输入、研究观察或研究者文件夹。

## 四项语言设置互相独立

点击顶部 **语言设置**，分别选择语言后点「应用」。可另存和载入只含四项选择的 JSON。

![日文操作、英文工作、中文组织、法文报告的配置](orgsim-profile.png)

|设置|示例|实际作用|
|---|---|---|
|研究者操作|日本語|菜单、主要控件与导航|
|Agent 工作|English|个人任务包和操作指令|
|组织原生|中文|选择已有材料版本，指定角色向组织发言或拟文时的语言|
|研究报告|Français|报告标题、分析文字与表格|

![日文界面保留中文组织名称](orgsim-ja.png)

组织的原始档案、引文、编号和历史答复不自动翻译。未译界面使用英文，部分技术提示仍为中英文。阿拉伯语支持从右向左排版。开场后本场的 Agent 与组织语言固定。语言指令不强制改变角色的选择。详见 [添加语言与回退规则](LANGUAGES.md)。

![法文报告示例，原始材料保留原语言](orgsim-fr-report.png)

## 本地运行与研究复核

请从**解压后的 0.10.0 软件目录**运行命令。运行时使用 Python 3.9 及以上版本的标准库。Windows 有 Python 启动器时，可将 `python3` 换成 `py -3`。也可使用包内的 `Start OrgSim.command` 或 `Start-OrgSim.cmd`。

```sh
python3 -B -m orgsim --validate dispatch
python3 -B -m orgsim --lang ja --agent-lang en --organization-lang zh --report-lang fr --path sessions/demo
```

单人试用时其余人物保持静默。使用外部 Agent 时，主持人需要为各席位准备独立会话并传递个人包，程序等待有效答复。应用不会自行创建模型会话或向模型平台发送资料。研究者要盲态参演时，请由另一人准备并启动场景，单独隔离本地文件权限。

以下示例先读取指定语言的说明，再核对档案、查看事件、导出法文报告。最后一条命令仅用于已有场次，使用只读快照，默认沿用保存的报告语言。导出时请使用新文件名。

```sh
python3 -B -m orgsim.guide --audience agent --lang en --chapter 5 --json
python3 -B -m orgsim.casebook --verify
python3 -B -m orgsim.casebook --event BM247
python3 -B -m orgsim.report --case --organization zh --lang fr --out case-fr.html
python3 -B -m orgsim.report --session sessions/demo --out snapshot.html
```

要重放首轮，请将软件包中的 `orgsim/cases/hewan.zip` 解压到新目录，按其 README 使用随附的历史代码。核对的是记录中的答复和终态，重新请模型作决定时可能出现其他结果。平台会话与轮次标识已转为一致代号，未分发平台管理记录或论文。

## English

Download [OrgSim 0.10.0 with full source](orgsim-v0.10.0.zip), extract it, and open **OrgSim.html** locally. Select **English** and choose **Hewan · Round 1**. Compare two schedules with recorded field visits. Inspect each person's information before reading the reply. For a new study, copy an initial configuration or build an unrelated organization. The example is fictional. The two observed trajectories do not establish a causal effect.

For a live session, use Python 3.9+ from the extracted directory. The four settings select the interface, agent instructions, organizational materials and report separately. Some advanced controls and diagnostics fall back to English or Chinese. No translation service or external model is invoked automatically. The complete package includes observer-only records. Give participants only the material authorized for their own role.

[Human guide](human.en.md) · [Agent guide](agent.en.md) · [Language packs](LANGUAGES.md)

## 版本与复核

- 完整软件包包含 Python 源码、静态页面、可扩展语言资源、示例、测试及可重放档案。解压后运行 `python3 -B -m unittest discover -s orgsim/tests`。
- 0.10.0 在本地完成 236 项自动化测试、64 组 Agent 与组织语言组合检查、八语手册与浏览器检查。移动端采用窄屏视口，未进行 Windows 原生环境实测。各译本尚未经独立母语审校。
- 软件 ZIP 的 SHA-256 为 `831361256c72eb2bcba950b62cdaff14112714f8158352adcfaaa7798f76f59d`。
- 旧版研究原型 0.5 仍可通过 [city](city/README.md)、[行政机构与办事原型](city/packs/hewan/sources.md)、[机制代码](mechanics/) 和 [复核样例](proof/) 查阅。旧版命令 `python3 -B -m city.room` 从仓库根目录运行。请为不同版本保留各自的场次目录。
