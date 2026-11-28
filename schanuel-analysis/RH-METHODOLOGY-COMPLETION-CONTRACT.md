# RH 全证明方法论整理完成契约

日期：2026-11-26

## 0. 目的

“整理黎曼猜想成果”在本工作区专指整理整个证明产生的方法论，而不是汇总顶层结论、
定理名或若干已经核验的局部接口。一个分支即使已有 Lean proof term、源码因果链或独立
checker，也只有在下面六个门同时闭合后，才允许标为 `complete`：

1. `M7`：七项方法论资产齐全，即因果链、正规化、预算、接口、失败证书、适用边界、
   形式化/计算工具；
2. `DP`：发现与证伪路径可复查，能说明旧路线为何不足、什么有限模型或源码结构暴露
   新机制、哪些候选被排除；历史顺序没有材料时必须明确写成不可重构；
3. `X4`：分别提炼新思路、新范式、新框架、新工具，不能用同一句抽象互相冒充；
4. `AC`：真实 supplier--consumer 活跃链闭合，import、constructor、同名声明和薄适配器
   不得冒充承重边；
5. `OQC`：同一对象、外层量词和费用所有者同时闭合，跨层运输无对象漂移、量词倒置或
   重复收费；
6. `FE`：source、compiled、semantic、axiom/artifact 身份按该分支所需强度闭合，并明确
   checker 的证明范围。

`closed` 表示该门已有退出证书；`partial` 表示已有主干但仍有承重缺口；`open` 表示尚无
可验收实例。`complete` 不是任一单门的别名，而是六门的合取。

### 0.1 研究单位与进度报告口径

本项目的整理单位是**整个证明过程中一个可复查的方法论环节**，不是一个定理结论、
一个 Lean 声明、一个局部引理或一个有限计算。每个环节的进度报告必须分别回答：

1. 该环节原来要克服什么障碍，承重输入、输出和因果链是什么；
2. 新机制如何被发现，哪些旧路线、自然猜测或近似替代已经被反例或审计排除；
3. 它分别沉淀出什么新思路、新范式、新框架和新工具，四类不得合并成一句摘要；
4. 对象、量词、正规化、预算和活动 consumer 如何贯穿该环节；
5. 哪些部分可迁移到超越数论，哪些依赖 RH 专用的分析、算术、自守或几何供应者；
6. 现有 source、compiled、semantic、axiom、kernel 和计算证据各自证明到哪里。

因此，任何单一结论的闭合只计入相应环节的局部证据，不得报告为“RH 成果已整理”；
Schanuel 侧的矩阵、Hasse、Smith、Gram 或 Roy 实验只作为迁移压力测试，不能替代 RH
证明过程的全量方法论整理。总进度只按十八包六门、十层八维和十一阶段生命周期三种
正交视图共同报告，不按结论数、文件数、checker 数或字段填充率折算。

`RH-WHOLE-PROOF-METHODOLOGY-TAXONOMY-AUDIT.md` 进一步把全量对象固定为七类：问题分解、
核心范式、引理与接口依赖、失败与修复、形式化工具、度量与有限处、可迁移性。十八包是
纵向证明阶段，七类是横向方法资产；任何一方都不能替代另一方。尤其是“某个结论已证明”
只落入对应阶段和分类节点的一条证据，不自动补齐发现路径、活动依赖、失败边界、费用
所有者、同对象度量或迁移退出证书。

## 1. 当前十八包验收表

下表刻意不计算百分比。文档数量、字段数量和 checker 数量不能线性折算为方法论完成度。

<!-- COMPLETION-TABLE-BEGIN -->
| id | 分支 | M7 | DP | X4 | AC | OQC | FE | package_status | 当前最小阻塞证书 |
|---|---|---|---|---|---|---|---|---|---|
| A01 | 共享基础 | closed | partial | partial | partial | partial | partial | partial | 全承重基础叶的对象键、活跃使用和版本锁定 compiled/axiom census |
| A02 | I1 单侧 Landau | closed | partial | partial | partial | partial | partial | partial | 独立零自由输出到统一 `VWinAt` 的同量词、同费用传递切片 |
| A03 | I2 有限 Fourier | closed | partial | partial | partial | partial | partial | partial | `ch_top -> ch_core` 的传递 compiled slice、factor owner 与最终 family consumer |
| A04 | I3 上同调/局部条件 | closed | partial | partial | closed | partial | partial | partial | 深层 PT/Euler/local-duality supplier 与同复形 compiled/axiom 闭包 |
| A05 | I4 辅助素数 | closed | partial | partial | closed | partial | partial | partial | `forall character, exists constants, forall host` 的下游统一量词与 compiled slice |
| A06 | II1 theta 强整除 | closed | partial | partial | closed | partial | partial | partial | `adm2` 深层供应和跨层共同 lattice/normalization/no-repeat-charge 证书 |
| A07 | II2 平均斜率 | closed | partial | partial | partial | open | partial | partial | II1 shifted lattice、II2 determinant line、II4 frame metric 的同对象等距桥 |
| A08 | II3 阿基米德高度 | closed | partial | partial | partial | partial | partial | partial | 21 条件逐供应者/量词/对象/consumer ledger 与跨层同对象桥 |
| A09 | II4 相对迹/frame | closed | partial | partial | partial | partial | partial | partial | `QUANT-RATE` 深层叶、active-family binding 和最终 A4 消费边 |
| A10 | III1 Selmer 计数 | closed | partial | partial | closed | partial | partial | partial | PT/Euler 深层供应者和 source-matched 对象的 compiled/semantic/axiom 闭包 |
| A11 | III2 几何余体积塔 | closed | partial | partial | partial | open | partial | partial | cross-cover `ChainCompositionCertificate`、共同 determinant line、`m(X)/L3` 摊销 |
| A12 | III3 Galois/局部输入 | closed | partial | partial | closed | partial | partial | partial | `LitLoc/LitAut` published fields 的逐字段语义、传递依赖和公理切片 |
| A13 | Jacquet--Shalika/刚性 | closed | partial | partial | partial | partial | partial | partial | 目录外 published suppliers、SmoothVector 41/42 与最小 compiled/axiom slice |
| A14 | theta/base-change/induction | closed | partial | partial | partial | partial | partial | partial | 全塔 `TowerState`、published supplier、character/local-component 与最终消费者对账 |
| A15 | determinant--slope 跨层桥 | closed | partial | partial | partial | open | partial | partial | chain-indexed same-object identity、once-paid composition 和 active terminal estimate |
| A16 | corpus 接口忠实性 | closed | partial | partial | partial | partial | partial | partial | 全承重 whole-record/typeclass/coercion/adapter 语义三角 census |
| A17 | 端到端装配 | closed | partial | partial | partial | open | partial | partial | 覆盖所有角色表示的单一对象图、量词图、费用图和失败 DAG |
| A18 | V1 kernel/导出验证 | closed | partial | partial | closed | partial | partial | partial | 本机完整复现、精确 proof-term edge table 与数学语义 ledger 的边界闭合 |
<!-- COMPLETION-TABLE-END -->

因此当前可准确陈述的是：十八包均已形成结构化方法论资产，但 `0/18` 达到上述六门全闭合；
这不否定已闭合的局部机制，只禁止把局部完成升级为“整个证明方法论已整理完”。

## 2. 新思路、新范式、新框架、新工具的区别

每个分支的 `X4` 必须交付四个不同对象：

- 新思路改变观察对象或矛盾载体，例如把逐层坏方向改写为共同 determinant-line 预算；
- 新范式是可重复的操作顺序，例如先饱和、后度量、再做有限/无限处统一收费；
- 新框架规定多模块组合契约，例如 provider-typed budget graph 或 once-paid tower；
- 新工具是能运行或核验的证书、接口、算法、linter 或 compiled slice。

只有启发但没有输入、输出、适用条件和失败模式，`X4` 至多为 `partial`；只有 checker 但没有
实际消除承重缺口，也至多为 `partial`。

## 3. 与 Schanuel 阶段的切换条件

不要求 RH 的每个历史细节都能重构后才开展任何 Schanuel 实验，但转入主证明攻坚必须满足：

1. 拟迁移工具在其 RH 来源分支的 `M7/X4` 已闭合或有明确、无害的边界；
2. Schanuel 候选对象已取得 `OQC` 实例，而不是仅有公式相似性；
3. 活跃 Gate consumer 可达，并有失败回路能把瓶颈送回对应 RH 方法论分支；
4. 每个关键桥都有独立的 same-object、quantifier-uniform、finite-charge-once 和
   weighted-metric 检查。

现阶段允许用 Schanuel 做迁移压力测试，但不因局部数值界或结构 `PASS` 宣称工具链成熟，
也不宣称 Schanuel 已证明。

## 4. 维护规则

任何 `package_status` 升级为 `complete` 时，六门必须全部为 `closed`，且“当前最小阻塞证书”
必须替换为可定位的退出证书。任何新发现的对象漂移、量词倒置、隐藏供应者或重复收费都应
先降低相应门状态，再继续补证；不得为了维持完成数字隐藏回退。
