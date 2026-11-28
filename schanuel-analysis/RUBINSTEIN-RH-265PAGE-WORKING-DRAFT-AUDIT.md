# Michael O. Rubinstein 的 265 页 RH 释读稿审计

审计日期：2026-11-28

## 0. 结论

用户所说“鲁宾斯坦/Rubinstein 一篇二百多或三百多页的黎曼猜想证明”，最可能指：

```text
The Alpöge–Claude proof of the Riemann hypothesis explained for the
Riemann zeta function

Claude Fable 5.2, Codex Astra 6.2, and Gemini Carbon
at the behest of Michael O. Rubinstein

Version 2. Working draft, 22 November 2026, 265 pages.
```

准确姓氏是 **Rubinstein**，名字是 **Michael O. Rubinstein**，主页位于加拿大滑铁卢
大学数学系域名。不是 Rubenstein，也不是 Alessandro Masullo。将其简称为“Rubinstein
的论文”可以理解，但标题页没有把 Rubinstein 列作通常格式的唯一作者，而是把三个 AI
系统列在首行，并写明由 Rubinstein 发起。

它不是一篇已经完成、可以脱离 Lean 独立核查的传统证明论文。作者原站和论文摘要都明确
标为 working draft；主不等式 `(M)` 没有在文中证明，而是被化归为 `(H0)`–`(H12)`
十三项假设，十三项没有一项在本文中被完整直接证明。文稿的价值是把形式证明的路线、
对象、预算和未展开接口翻译成古典解析数论语言。

必须分开三个状态：

1. **265 页自然语言稿**：未完成的工作稿，未见期刊接收或正式同行评审记录。
2. **Alpöge–Claude Lean 对象**：Rubinstein 与 Andrew Sutherland 的公开日志报告了多种
   kernel 重放、独立 kernel 和定理陈述比对均通过；这是形式对象的独立机器核验，不能
   自动补全 265 页稿省略的自然语言论证。
3. **数学界/Clay 状态**：Clay 页面在本次审计时仍把 RH 列为 Active。形式核验、传统
   同行评议和千禧年奖认定是三种不同流程。

```text
IDENTIFIED_PERSON:                    Michael O. Rubinstein
IDENTIFIED_DOCUMENT:                  zeta-paper_v2.pdf
TITLE:                                The Alpoge-Claude proof ... explained for the Riemann zeta function
VERSION:                              2, working draft, 22 November 2026
PDF_PAGES:                            265
V1_PAGES:                             164
ARXIV_OR_JOURNAL_IDENTIFIER_SHOWN:    NONE
TRADITIONAL_HUMAN_READABLE_PROOF:     INCOMPLETE
MAIN_INEQUALITY_M_PROVED_IN_PAPER:     FALSE
H0_TO_H12_PROVED_OUTRIGHT_IN_PAPER:   NONE
LEAN_OBJECT_INDEPENDENTLY_RECHECKED:  REPORTED_TRUE
PEER_REVIEW_OF_265_PAGE_DRAFT:        NOT_ESTABLISHED
CLAY_STATUS_AT_AUDIT_DATE:            ACTIVE
SCHANUEL_PROVED_BY_THIS_DOCUMENT:      FALSE
```

## 1. 文件身份、版本和同名消歧

Michael Rubinstein 的原始入口页：

- [Alpöge/Claude proof of the Generalized Riemann Hypothesis](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/)
- [v2 PDF，265 页](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/zeta-paper_v2.pdf)
- [v2 LaTeX 源码](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/zeta-paper_v2.tex)
- [Michael Rubinstein 主页](https://www.math.uwaterloo.ca/~mrubinst/)

原站给出的版本链是：

| 版本 | 日期 | 页数 | 原站状态 |
|---|---:|---:|---|
| v1 | 2026-11-21 | 164 | earlier version |
| v2 | 2026-11-22 | 265 | working draft |

PDF 元数据和实际页数均为 265。原站没有给出 arXiv 编号、DOI、期刊投稿或接收信息；
本次检索也没有找到该题名的 arXiv 或 MathSciNet 正式记录。因此当前最可靠的版本标识是
Rubinstein 原站的 `zeta-paper_v2.pdf`，不是数据库中的已发表论文。

另一个容易混淆的 200–300 页文件是 Arizona State University 的 Jimmie Adriazola 所维护
的独立重构项目：

- [RH-Alpoge-Reconstruction](https://github.com/jimjamzola/RH-Alpoge-Reconstruction)

该仓库保存过 287/297 页版本；2026-11-26 的 current working manuscript 已压到 117 页。
仓库明确说仍是 conditional reconstruction，且与原 Lean archive 的对应尚不完整。因此：

```text
Rubinstein v2: 265 pages, zeta-only explanatory guide.
Adriazola archive: 287/297 pages, separate reconstruction.
Masullo: 940 pages, unrelated claimed proof.
Rubenstein: no matching author for the identified 265-page document.
```

## 2. 目录和论证骨架

文稿分三部分。

### Part I：证明如何运作（第 3–27 页）

1. 从零点转到一个素数幂平滑和 `G(x)`；
2. Chebyshev 的“整除性对大小”方法为何不足；
3. 构造具有平滑指数的可除对象；
4. 修复整除、大小和秩三个缺陷；
5. 得到主不等式 `(M)`；
6. 从分格平均回到 `G(x)`；
7. 解释 `(M)` 的 theta-lift、格和斜率来源；
8. 解释为何链长优化给出临界指数 `1/2`；
9. 与 Alpöge 公告建立词典；
10. 推广到 Dirichlet `L` 函数；
11. 文献说明；
12. 已证明/未证明状态表。

### Part II：解析数论归约（第 30–58 页）

它证明：若有主不等式 `(M)` 和两个 Dirichlet 特征估计 B、C，则可推出
`G(x) << x^(1/2+epsilon)`，进而排除临界线右侧的零点。这里主要用 Mellin 变换、
Landau 型符号论证、显式素数和与长区间覆盖。

### Part III：被引用输入的展开（第 61–265 页）

| 节 | 内容 | 页码 |
|---|---|---:|
| III.1 | 辅助素数与 Estimate B | 61 |
| III.2 | 大尺度字符估计 C | 67 |
| III.3 | 两组 columns `T2,T` | 69 |
| III.4 | theta kernel 的大小 | 72 |
| III.5 | 惰性素数处的整除性 | 86 |
| III.6 | 从导数整除到格 | 97 |
| III.7 | 大小界的算术输入 | 118 |
| III.8 | trace formula 与像的一般位置 | 136 |
| III.9 | Galois cohomology 分母界 | 151 |
| III.10 | 构造对象 | 169 |
| III.11 | 从十三项假设推出 `(M)` | 193 |
| III.12 | lemniscate 完整模型 | 223 |
| III.13 | 195 项外部结果清单 | 251 |

## 3. 核心新工具和方法论

### 3.1 格版本的 Chebyshev 原理

普通 Chebyshev 方法比较一个整数的素因子整除度与绝对值。这里把“整数”替换为格之间
的线性映射：有限素数处的整除度进入格指标，复嵌入处的大小进入算子范数，再用
Harder–Narasimhan/斜率过滤比较。真正的对象是 based determinant line，不是单个数值。

### 3.2 高度二形式群产生平滑整除增益

在惰性素数处，特定 theta kernel 在高度二对数坐标中的导数满足接近

```text
a(1/p + 1/p^3 + ...) - O(1)
```

的整除下界，避免经典阶乘估值中大量 floor-function 误差。lemniscate 模型被完整算出；
一般 kernel 的积分性是假设/Lean 输入，并未在稿中完成。

### 3.3 多级 theta lift 是“增益—复杂度链”，不是形式重数

链包含约 `m` 次酉群间 theta lift。每级贡献有限处整除增益，也增加维数、格余体积、
Petersson 范数和分母成本。端点误差约为 `x/m`，逐级累积误差约为 `m`；取
`m about sqrt(x)` 后得到 `1/2`。这与“对一个解析函数反复求导以提高零点重数”不是
同一个命题。

### 3.4 多映射覆盖目标斜率

单个源格秩小于目标格，只能控制目标的最大斜率。证明改用一族 maps，通过 relative
trace formula 的二阶矩、pairing 和一般位置估计，证明其像覆盖几乎全部目标方向；再将
rank/codimension 界积分成 mean-slope 界。这是从“一条短向量”升级到“一个分布良好的
rank packet”的关键范式。

### 3.5 twist 自由度与分母的上同调控制

中间 lift 可用 characters 扭曲而不改变最终 period。不同积分模型之间的比较产生分母，
每步误差被 Galois cohomology 长度控制；工具链涉及 Iwasawa theory、p-adic Hodge theory、
seesaw identity 和 Bessel periods。稿中只证明“若有 cohomology 界和 comparison inequality，
则得到分母界”，并没有补出这两个核心输入。

### 3.6 分格、平移和字符平均

有限处增益先只出现在特殊 residue cells。对 translates 平均消去列条件，剩下三个二次
特征扭曲和；再用辅助素数及 Dirichlet `L` 函数估计控制它们。这把局部选择性增益转成
对所有素数的全局估计。

## 4. 关键跳步和未完成接口

论文自己在 §I.12 给出了最可靠的缺口清单。

1. **构造与全尺度供给**：尚需构造所有 Hermitian spaces、格、theta-lift 链、levels、
   weights、translates 和 labels，并在任意大区间的每个所需尺度统一供给这些数据。
2. **一般 theta kernel 的积分性**：高度二对数坐标中的 Hypothesis (B) 只在 lemniscate
   示例中完整证明；长轨道还需要 duality、ordinary-row operator 和所有 frame/label 的兼容。
3. **同一格上的局部到全局传输**：`Val`、`Lat`、glued lattice 的局部比较和十一项 loss
   的总界仍来自 Lean 输入。
4. **大小公式**：Rallis inner-product、period、mass、covolume、local index 等十一项输入
   没有在文中逐一核验并完成正规化匹配。
5. **rank/general-position**：relative trace formula 的 moment estimates、projection loss、
   Bessel pairing，以及 Corollary T2 的 subspace 条件被引用；尤其必须证明整除、height、
   rank 三种估计作用于同一个 map、同一 norm 和同一 lattice。
6. **分母**：Theorem G 的 Galois cohomology 界和 comparison inequality 被引用；作者称
   Lean 中若干步骤没有找到已发表对应物。
7. **外部定理审计**：195 个“published results”条目的文献匹配主要凭记忆提出，尚未
   系统核对假设与正规化。
8. **非紧酉群对象**：中间若干 `U(Y_j)` 非紧，稿中没有给出其 forms 的完整古典描述。
9. **逻辑终点**：§III.11 证明的是 `(H0)`–`(H11) => (M)`，以及 `(H12) => RH`；
   它明确说十三项假设没有一项在本文中被 outright proved。

因此这篇稿可以作为路线图、接口规范和错误预算账本，不能当作一篇已完成的传统证明。

## 5. 形式核验与发表/评审状态

Rubinstein 的独立检查页报告：175,187 个模块编译通过；五个主定理只依赖 Lean 的三个
标准公理；所有模块经过 Lean kernel 重放；nanoda 独立 kernel 检查了依赖闭包中的
1,484,729 个 declarations。MIT 的 Andrew Sutherland 页面还报告了额外 kernel、sandbox
build 和 statement comparator 的通过结果：

- [Rubinstein: An independent check of the Lean proof of RH and GRH](https://mrubinst.github.io/grh-lean-verification/)
- [Sutherland: Verification files for the Lean proof](https://math.mit.edu/~drew/grh/)

这给形式对象很强的机器核验依据。但它回答的是：给定 Lean/Mathlib 定义和 kernel 的
可信性，闭合 proof term 是否具有声称的类型。它不等于：

- 265 页稿已把 proof term 翻译成完整人类证明；
- 195 项文献输入的传统出处、假设和正规化已全部经专家核对；
- 论文已通过期刊同行评审；
- Clay 已完成千禧年奖认定。

Clay 在审计日仍列 RH 为 Active：

- [Clay Mathematics Institute: Riemann Hypothesis](https://www.claymath.org/millennium/Riemann-Hypothesis/)

所以最准确的状态表述是：**形式证明对象已有多重公开机器复核报告；265 页自然语言稿仍
是明确未完成的工作稿；传统学术评议与官方认定尚不能从这些材料中推定完成。**

## 6. 对 Schanuel 工具链可迁移的范式

### 高价值候选 A：同对象的“有限增益—无穷成本”斜率不等式

把 p-adic divisibility、Smith/Fitting 长度、复嵌入 Gram/height 绑定到同一个 based map，
再用斜率过滤做一次性结算。这直接支持当前 Schanuel 工具链的 same-object owner 原则。
任何只在抽象同构后配对的有限商和复小量都不够。

### 高价值候选 B：从单短向量转向 jointly-spreading packet

RH 路线不是反复使用一个 map，而是用许多小 map 的像覆盖目标的大部分斜率层。对
Schanuel，这提示：Roy-small 多项式格应当证明在 P* 型有限商、W-spectral blocks 或
conormal quotient 上的 joint injectivity / residue surjectivity，而非只找一个短向量。
但 real/Arakelov rank spreading 不自动推出 mod `16` 满射，还必须增加 2-adic saturation
或 character-matrix 定理。

### 高价值候选 C：多级 theta 的正确解释

可迁移的是“每级增加一个可量化的局部估值增益，同时把 norm、rank、denominator、bad
part 统一摊销”，不是“形式 θ 层等于新节点或新重数”。这与现有虚拟节点审计一致：
theta levels 若不改变半单谱，就不能免费删除 HCIZ 的节点容量缺口。

### 高价值候选 D：坏方向的小秩稀释

若困难方向只占指数小的 rank proportion，则允许其单独高度较大；关键是把其贡献按
codimension 积分进 mean slope，而非要求整个算子都有均匀小逆。这可用于 Roy packet 的
异常 Smith directions 和 relation/conormal descent。

### 中等价值候选 E：扭曲选择与 cohomological denominator ledger

在保持终端 period/mark 不变的条件下，用中间 character twists 选择较好的积分模型，再
用 cohomology 控制所有比较分母。这可能启发 Schanuel 的 bi-place tower 或 MOHP 中间模型
选择；但目前没有适用于指数代数簇的对应 cohomology theorem，不能直接移植结论。

### 中等价值候选 F：高度二形式群的平滑估值

“用 formal-group logarithm 把 floor-heavy factorial valuation 变成平滑几何级数”值得在
`G_a x G_m`、p-adic exponential 和 divided-power envelope 中寻找对应物。必须重新证明
kernel integral、ordinary/Hasse lattice comparison 和 same-object attachment，不能把
lemniscate 的惰性素数公式直接套到 Schanuel。

### 不可直接迁移

Mellin/Landau 的零点到素数归约、二次特征平均和 Dirichlet `L` 函数零密度估计是 RH
特有的解析终局，不提供 Schanuel 的代数独立性判据。它们可借鉴预算结构，不能替代
指数图像上的 multiplicity/zero estimate。

## 7. 建议的研究使用方式

这份 265 页稿最适合按接口而不是按“已证定理”使用：

```text
local valuation supplier
  -> common saturated lattice
  -> family of small maps
  -> joint image/rank theorem
  -> mean-slope inequality
  -> once-paid denominator/cohomology correction
  -> terminal global inequality.
```

迁入 Schanuel 前，每一箭头都要记录：对象键、积分基、有限商、复度量、map 的字面公式、
rank/covolume、分母和 smallness。Rubinstein 稿最重要的负面经验也是：一旦同一个 map 的
整除、大小与 rank 尚未完成对齐，即使十三个接口在 Lean 中都有来源，自然语言证明仍然
不能宣告闭合。

## 8. 来源清单

### 原始材料

1. Michael O. Rubinstein，项目入口与版本说明：
   <https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/>
2. v2 工作稿，265 页：
   <https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/zeta-paper_v2.pdf>
3. v2 LaTeX：
   <https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/zeta-paper_v2.tex>
4. Rubinstein 的 Lean 独立检查记录：
   <https://mrubinst.github.io/grh-lean-verification/>
5. Andrew Sutherland 的独立核验记录：
   <https://math.mit.edu/~drew/grh/>
6. Jimmie Adriazola 的独立重构仓库，用于文件消歧：
   <https://github.com/jimjamzola/RH-Alpoge-Reconstruction>
7. Clay 当前 RH 页面：
   <https://www.claymath.org/millennium/Riemann-Hypothesis/>

### 来源等级说明

正文结构、页数、缺口和方法论全部以 Rubinstein 原站 PDF/LaTeX 为主；形式核验状态采用
Rubinstein 与 MIT 的可复现日志页面；Clay 页面只用于官方问题状态。搜索引擎摘要、社交
媒体和二手新闻没有用于判定论文正确性。

