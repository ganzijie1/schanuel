# RH 全集语义 census 第 4 批：二阶矩 selector、短向量与局部亏损

日期：2026-11-26

## 0. 范围

本批继续使用 803 模块、477124 行的权威可读全集，审计 `ShortAndEnough` 的九个直接
承重上游模块，共 4495 行：

- `Spanning/SecondMoment/{PositiveType,FewTranslates,SpanningTheorem}.lean`；
- `UpperBound/Size/{ClassCount,Estimates,ShortColumns,ArchimedeanSize}.lean`；
- `UpperBound/Divisibility/LocalDivisibility.lean`；
- `UpperBound/Seesaw/SeesawIdentity.lean`。

累计固定审计范围为 32/803 模块、11720/477124 行。仍有 771 个模块、至少 465404 行
未完成逐声明语义闭合。状态为 `full_census=false`，不声称 RH 或 Schanuel 已证明。

## 1. 二阶矩到分布式 selector

`FewTranslates` 给出一个与具体自守背景无关的线性代数引擎。设有限群 `Gamma` 酉作用
于目标空间，`pr0` 是与作用可交换的正交投影，`B` 是源到目标的线性映射。若

```text
pr0 B 近等距，误差 epsilon；
dim(range pr0) * sum_s ||B* rho(s) B||_HS^2
  <= |Gamma| (1+epsilon) dim(source)^2，
```

则 `isSpread_of_second_moment` 证明 translates `pr0 rho(s) B` 满足 `IsSpread`。这不是
平均意义的存在性终点；`IsSpread.exists_few_le_finrank_iSup_range` 再用贪心覆盖推出：

```text
#t * dim(source)
  <= (5/2)(1+log(1/(16 epsilon))) dim(target)，
dim(sum_(s in t) range(B_s))
  >= (1-16 epsilon) dim(target)。
```

`SpanningTheorem.isSpread_goodPoincare` 逐项供应酉性、投影交换、近等距和二阶矩界；
`ShortAndEnough.exists_le_finrank_iSup_range_normalizedPoincare` 实际消费贪心结论。因而
活动链为

```text
positive-type / second moment
  -> near-isometry and Hilbert--Schmidt moment
  -> IsSpread
  -> logarithmically many translates
  -> almost-full target rank.
```

### 对 Common--Roy 的直接转移

这给 G1“distributed selector / balanced right inverse”一个严格可测试的替代规格。无需
先构造逐坐标右逆；可以在固定自然 Roy 内积下构造一族关系保持的 translates `B_s`，
证明：

1. 投影后的平均近等距；
2. `sum_s ||B* B_s||_HS^2` 的二阶矩接近 Welch 下界；
3. translates 与关系商、lowering、evaluation 使用同一个 object key。

则贪心定理自动给出仅有对数损失的少量 selector。当前 Common--Roy 尚未供应这三个
同对象假设，所以这是新工具接口，不是 G1 已闭合。

## 2. 强制局部条件而只支付加性余维

`ShortColumns` 构造

```text
ramifyingOp(S)=product_(w in S) (1-z_w)，
```

其中每个 `z_w` 是有限阶 scaling action。`ramifiedSourceForms` 精确等于
`ramifyingOp(univ)` 的像。关键不是这个乘积的形式，而是两个同时成立的控制：

- `finrank_ker_ramifyingOp_le`：每加入一个局部约束，kernel 余维费用至多
  `dim(source)/(N-1)`，总费用线性相加；
- `isShort_ramifyingOp`：加入 `#S` 个 difference operators 只把短性预算乘以 `4^#S`。

因此 `span_isShort_ramifiedSourceForms_eq_top` 得到满足全部局部 mean-zero 条件且仍短的
生成族。对 Schanuel 的候选用途是：用有限阶/近有限阶的 difference operators 强制
relation、constant、evaluation compatibility；但必须同时证明 kernel 余维和自然 Roy
范数费用，不能只证明代数消失。

## 3. 同一个局部误差同时支付 valuation 与 colength

`LocalDivisibility.exists_err_gaugeLe_compositeLift` 的输出不是两套无关估计，而是一个
共同函数 `err(p)`，同时满足：

```text
err(p)>=0；
split 或 cutoff 外的非异常 p 上 err(p)=0；
任意有限 U 上 sum_(p in U) err(p) log p <= errorUnit；
存在局部子模 S_p，colength exponent <= err(p)*dim(source)；
S_p 上 lift valuation >= gain(p)-err(p)。
```

同一个 `err(p)` 同时控制“为了得到 divisibility 丢掉多少子空间”和“剩下向量获得多少
p-adic 增益”。这是全局 `D_N` 控制的精确 RH 模板：Roy 线不能分别证明一个小
localization denominator 和一个大 valuation gain；两者必须由同一逐素数 defect 见证，
再证明 `sum_p defect_p log p` 是 boundary-scale。

## 4. seesaw 的同对象绑定

`seesaw_identity` 给出单一 `c in C^x`，它不依赖 source form `phi`，也不依赖 twist
`vartheta`。对每个 twist 可以选择 chain datum `Psi`，但恒等式逐个 ramified source form
成立：

```text
lowerChain_vartheta(Poincare(phi))
  = c * compositeLift_vartheta,Psi(phi).
```

`ShortAndEnough` 固定 `seesawConst` 后实际用该同一个常数把解析短性和 p-adic
divisibility 放到同一个 `normalizedPoincare` 上。这说明“存在一个小辅助对象”和“存在
一个整辅助对象”不足；需要一个与输入向量无关的非零标量把两种 realization 逐向量
绑定。

对 Schanuel，这对应 FREA 所需的 same-selected-`P` comparison：解析小值端与关系商/
jet 端之间的比例或比较同伦必须独立于 Roy 系数向量，且非零性、有限位费用和自然度
均受控。当前 typed Spencer 单元满足 same-`P`，但尚无覆盖完整 folded endpoint 的
seesaw 型全局绑定。

## 5. Archimedean 与有限位增益的精确抵消

`ArchimedeanSize.mainAmount_sub_add_two_mul_sum_gain` 把有限素数增益精确放回主长度：

```text
mainAmount - m*totalRemainder + 2*sum_p gain(p)log p
 = m*#aPlaces*mainPrimeSum + m*k*sum_tau jetSize(weight(tau)).
```

`weylNormSq_compositeLift_le` 的 Archimedean 上界保留同一个
`+2*sum gain(p)log p`。随后 `invGainFactor` 的 Archimedean 高度以负号支付它。换言之，
有限位增益不是免费奖励，而是经过一个同对象正规化因子与无穷位费用精确结算。

对 Roy/FREA 的要求相同：任何 p-adic Smith/Spencer 增益必须在固定自然度量中扣除其
Archimedean compensator 高度；只报告 unit Smith 块或 primitive content 不能产生全局
正缺陷。

## 6. 对当前 Schanuel 门的影响

本批没有改变 Gate I 状态，但把两个开放项改写为更强、更可操作的供应器：

```text
G1-selector:
  same-object near-isometry + HS second moment + commuting projection
  -> logarithmic-size distributed selector；

global-D_N/FREA:
  one per-prime defect controls both colength and valuation
  + one input-independent seesaw comparison
  + Archimedean compensator accounting.
```

下一步应优先在 primitive linear-prime Roy endpoint 上计算自然内积下的 translate
second moment，并检查完整 typed production faces 是否产生一个共同 `defect_p`；这比继续
对抽象矩阵做无度量的 Smith 化更接近 Gate I。

机器核验：`computations/rh_full_corpus_selector_local_defect_census_batch4.py`。

