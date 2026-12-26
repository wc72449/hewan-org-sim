# OrgSim 0.10 · 语言设置及扩展 / Language packs

工作台顶部「语言设置」提供四项独立选择。旧版 JSON 场景可直接导入。离线页在浏览器允许时记住本地偏好，场景数据仍须单独导出。可点「保存设置」生成仅含四个语言代码的 JSON，换设备后「载入设置」并「应用」。偏好文件不是场景。参与者不能通过改个人界面语言改写已经固定的组织语言和 Agent 工作语言。

|键|范围|例子|
|---|---|---|
| `ui` | 研究者界面及菜单 / Interface | `ja` 日本語 |
| `agent` | 个人工作包的操作说明 / Agent instructions | `en` English |
| `organization` | 可用的组织文本及对外用语要求 / Records and outward communication | `zh` 中文 |
| `report` | 导出报告的叙述与表格 / Generated report | `fr` Français |

```json
{"ui":"ja","agent":"en","organization":"zh","report":"fr"}
```

```sh
python3 -B -m orgsim --lang ja --agent-lang en --organization-lang zh --report-lang fr --build study-ja.html
python3 -B -m orgsim --lang ja --agent-lang en --organization-lang zh --report-lang fr --path sessions/demo
python3 -B -m orgsim.guide --audience agent --lang en --chapter 5 --json
python3 -B -m orgsim.report --case --organization zh --lang fr --out case-fr.html
python3 -B -m orgsim.report --pack study.json --organization zh --lang ar --out setup-ar.html
python3 -B -m orgsim.report --session sessions/demo --out snapshot.html
```

最后一条须有已开场的本地数据库，文件夹名按实际修改。只读报告沿用保存的语言设置，也可用 `--lang` 单次覆盖输出语言。草稿报告只描述初始配置，案例报告依据已归档的原始证据，已保存场次的报告只包含快照计数及校验信息。使用尚不存在的输出文件名。详细机器复核仍用 `orgsim.review`，其字段名与原始材料保持稳定。请单独保管含个人资料的复核数据。

The four settings control different parts of a study. Use the header menu to save a preferences file, load it on another device, then apply it. Export your scenario separately. In the command examples, supply a real scenario or an existing session where indicated. Reports use new file names. A saved-session report uses the recorded preferences unless overridden. It counts resolved and outstanding submissions and job receipts without exporting private replies. A draft report describes only starting conditions. The historical case report retains the original evidence. No external translation service is invoked.

## 新增一种语言 / Add a locale

以意大利语 `it` 为例。在解压后的项目中使用下列相对路径。所有文件用 UTF-8，代码用注册的语言标识。新增文件后重启本地程序并重新构建静态页。

1. 复制 `orgsim/locales/ja.json` 为 `orgsim/locales/it.json`，将 `code` 改为 `it`、`name` 改为 `Italiano`，按语言方向填写 `dir` 的 `ltr` 或 `rtl`。翻译 `ui` 的值，保留英文键。按原顺序翻译 `guide` 的 27 项。未覆盖的界面词条显示英文。语言包应像代码一样经过审查，勿装入不受信任的 HTML。
2. 从 `orgsim/guides` 中复制两份英文原稿，建立 `human.it.md` 与 `agent.it.md`。首行保留一级标题，保留 01 至 10 的二级标题编号，以及代码围栏和 JSON 字段。两本齐备且标签有效后进入手册选择器。手册选择可独立于工作台语言。
3. 在 `orgsim/locales/agent/it.json` 配置工作指令。可用下方命令提取现有日文结构做翻译底稿。保留策略中的 `%s`、程序键、动作代码和校验值。不完整工作指令会有英文回退。人物自主决定是否沟通，程序不会强制改写人说的话。
4. 复制 `orgsim/locales/report/en.json` 为 `it.json`，保留字段和花括号中的变量，翻译模板。缺译按英文模板补充。新语言的组织文本可用 `{"it":"Ufficio","en":"Office"}` 表达。没有译文时使用可用版本，单一文本和历史存档原样保留。
5. 从软件根目录验证并重新构建。若输出文件已存在，请先使用新名称。独立阅读器可用 `orgsim.guide --audience human --lang it --html --out Guida.html` 导出。

```sh
python3 -B -c "from orgsim import languages as l; import json; print(json.dumps(dict(l.AGENT['ja'],policy=l._POLICY['ja']),ensure_ascii=False,indent=2))"
python3 -B -m unittest discover -s orgsim/tests
python3 -B -m orgsim --lang it --build Studio-it.html
```

To register another language, copy a locale JSON file and set its code, native name and direction. Keep UI keys stable and translate all 27 ordered reader labels. Supply both ten-chapter Markdown books in `orgsim/guides`. Add the corresponding agent instructions under `orgsim/locales/agent` and report templates under `orgsim/locales/report`. Preserve placeholders, IDs and protocol keys. Restart and rebuild. Menu coverage varies by language. Some technical screens and validation messages remain in English or Chinese. Original strings and historical records are preserved. Translations are provided for research use and have not received independent native-language review.
