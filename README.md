# poteto-optimize · 大白话驱动的 Codex Skill

说清遇到了什么，交给 Codex 选择方法、执行、核对结果。用中文就行。

> “点了一下没反应，我又点了一下，结果扣了两次。先用假数据看看，别动线上。”

先用隔离样例检查重复提交。同一笔请求重试只能生效一次，两笔金额相同但流水号不同的请求都要保留。确认数据没错，才有意义继续排查为什么反馈慢。

[安装](#安装) · [七类方法](#七类方法) · [短句入口](docs/short-prompts.md) · [验收用例](skills/poteto-optimize/references/regression.md) · [来源索引](skills/poteto-optimize/references/sources.md)

## 安装

在 Codex 里发送下面这句话即可请求安装。仓库里只有一个 Skill，日常使用无需运行本仓库的测试脚本。

```text
请用 skill-installer 从 https://github.com/xiujiayou888-xiuxiu/poteto-optimize/tree/main/skills/poteto-optimize 安装到个人技能目录。如果已经安装，先比较差异，不要覆盖我的本地修改。不要改 AGENTS.md。
```

也可以下载 [仓库 ZIP](https://github.com/xiujiayou888-xiuxiu/poteto-optimize/archive/refs/heads/main.zip)，解压后把整个 [skills/poteto-optimize](skills/poteto-optimize) 目录放进你的 Codex 技能目录，保留 `references/`。例如使用 `CODEX_HOME` 的本机环境可放在 `$CODEX_HOME/skills/poteto-optimize/`。已有同名目录时先备份、比较。重启 Codex 后，在新对话里试一条自然请求。

**第一次试用**：发“导入总多一条。用内存小样比较同一笔重试和两笔同额请求，跑完告诉我差别。”核对执行记录里是否真的跑过两组输入，以及回答有没有给出可复核的输出。

若当前客户端未自动选择，可以显式输入 `$poteto-optimize` 加上问题。需要让“好了么”“继续”“好”也能结合上下文判断时，按[可选说明](docs/short-prompts.md)合并短句规则。安装 Skill 本身不会改你的全局配置。

## 七类方法

| 你可以这样说 | 方法 | 值得检查的交付 |
| --- | --- | --- |
| 每次都只给我一个总数，我要能直接照着上次做 | [需求对齐](skills/poteto-optimize/references/intent.md) | 用能区分两种理解的例子验收 |
| 记录一多，打开就要等 | [性能](skills/poteto-optimize/references/performance.md) | 相同条件下的耗时和测量边界 |
| 修过的又犯了 | [正确性](skills/poteto-optimize/references/correctness.md) | 失败对照、修复结果、回归检查 |
| 这两份说明到底听谁的 | [代码与规则](skills/poteto-optimize/references/codebase.md) | 冲突位置、生效依据、最小改法 |
| 每次断了又得从头来 | [工作流](skills/poteto-optimize/references/workflows.md) | 实际断点、复用条件、续跑验证 |
| 只能先动一个地方，你怎么选 | [全局审计](skills/poteto-optimize/references/global-audit.md) | 影响、优先级、验收和回退 |
| 那个提速百倍的说法哪来的 | [出处查询](skills/poteto-optimize/references/sources.md) | 作者、原帖、日期、改写边界 |

普通改字、引用和翻译直接做。明确只聊或只读时守住范围。没有上下文的新对话不能凭空恢复上次任务。自动选择受客户端和模型影响，百倍提速只是一种探索目标。

## 五种口语场景

下面的做法来自[四条公开分享](skills/poteto-optimize/references/sources.md#设计探索纠错与迭代)，具体的验证步骤由本项目补充。它们沿用上面的七类方法。

| 你可能会说 | 处理方式 |
| --- | --- |
| 怎么又拖到最后才发现没填 | 找到最早能判断的环节，验证错误能被拦住、合法输入还能继续 |
| 怎么看着还是那套东西 | 保留已经定下的部分，换一个实质做法，默认只做一个方向 |
| 我想试试几种完全不同的用法 | 同一任务做可比较的粗样，按你要的数量和形式交付。需要预览时再做切换 |
| 我自己都用不起来，留着有啥用 | 拿上次实际使用和原来的做法比，只选一个值得下一步验证的猜想 |
| 这段谁都不敢碰，整理完别弄坏 | 用同一组输入对照改动前后的结果、失败方式和副作用 |

最终目标决定是否触发。说“只把按钮从‘换个思路’改成‘重试’”只会改文字。原型数量、反复构建的次数和验证规模都没有固定配额。

## 怎么验收

运行 `python tests/check.py` 检查包结构、文档链接和来源编号。再用[行为用例](skills/poteto-optimize/references/regression.md)单独验证选择与执行。检查时把选对方法、得到正文、实际做完三项分开，普通小改另作对照。

## 来源与许可

这是独立维护的中文社区项目，受 [Lauren Tan (@poteto)](https://x.com/poteto) 的公开分享和 [pstack](https://github.com/cursor/plugins/tree/main/pstack) 启发。中文操作说明由本项目整理改写。短句规则和验收用例是本项目的设计。项目与原作者及相关平台无官方关联。

本项目原创部分采用 [MIT](LICENSE) 许可。外链所指的帖子、文章、演讲和其他项目归相应权利人所有，按原有条款使用。索引用于追溯，不保证所有外链始终可用。
