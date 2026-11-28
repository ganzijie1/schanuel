# F13 / A3：trace cluster 类型化 provider 到活动 family consumer 的绑定审计

## 结论

F13 可以在 trace cluster 内部部分关闭，但不能关闭到 A4/RH 脊柱。

- II4 已从 `LinkS_at` 实例化到 family-level `LinkS Fm C0`，并在 `linkGLOBAL_of` 中以实际出现 `hFr cPr cCo lS lI lD` 被消费。
- II3 已从 `WordFacts` 经 `linkDIV_at_words`、`linkDIVt_of_rows` 提升到 family-level `LinkDIV`；其中 `LinkEta Fm` 和 `DIVinN Fm` 是显式前提，不是隐藏结论。
- II2 的已审计 `slope_bounds : BoundsMu` 没有进入这条链。实际 `LinkMu` 由 `linkMu_of_linkDIV` 经 `LinkDIV + NuFullF + MuRank + MuTu + MuDGam` 供应，源码没有调用 `slope_bounds`。因此“II2 slope provider = LinkMu provider”是禁止的同名/同义猜测。
- 三个 family 字段在 `GlobalTheoremInputs Fm Cabs CH C0` 使用同一个 `Fm : FamP eps`，随后由 `linkGLOBAL_of` 汇入 eventual `ChainTied`。但 A4 机器切片没有 trace-cluster 节点或边，故到 RH 活动脊柱的终端 omission 仍然存在。

这里的“已绑定”只指这条最小接口链存在源码级 family 实例与实际 consumer occurrence；`StandingHypotheses`、`BridgeRows` 内部深层供应者的全量量化统一和 compiled closure 仍保持 OPEN，不与 II4 总审计中的 `II4_ACTIVE_FAMILY_BINDING=OPEN` 冲突。

机器真源为 `rh-f13-trace-cluster-binding.json`，本轮不作数学完成声明。

## 最小实际链

```text
II4:
LinkS_at(Fm.D x i, Fm.L x i, u, u', eta0, eta1, e0)
  -> linkS_of_standing_hypotheses
  -> LinkS Fm C0 -----------------------------------+
                                                        |
II3:                                                   v
wordFacts_of_face -> WordFacts                         GlobalTheoremInputs
  -> linkDIV_at_words -> LinkDIV_at                    (same Fm prefix)
  -> linkDIVt_of_rows -> LinkDIVt                      |
  --[LinkEta + DIVinN]--> LinkDIV Fm Cabs CH ----------+
                                                        |
alternate LinkMu route:                                |
LinkDIV + NuFullF + MuRank + MuTu + MuDGam              |
  -> linkMu_of_linkDIV -> LinkMu Fm -------------------+
                                                        v
                                                   linkGLOBAL_of
                                                        |
                                                        v
                                              eventual ChainTied
                                                        X
                                                   no A4 edge
```

## 对象键、前缀与消费位置

| 层 | 精确 object key | family prefix | charge owner | actual consumer occurrence | evidence stage |
|---|---|---|---|---|---|
| II4 local | `(D=Fm.D x i,L=Fm.L x i,C0,GamOf L,eta0,eta1,e0,u,u')` | `eps,Fm,x>=x0,i` | `duS/Dstar` 与 wordwise HS defect 在 `LinkS_at` | `linkS_of_standing_hypotheses` 构造该实例 | source-exact local |
| II4 family | `LinkS Fm C0` | `exists x0, forall x>=x0,i` | frame threshold `xF`；无额外加法常数 | `linkGLOBAL_of` 的 `hFr ... lS ...` | source-exact family |
| II3 word | `(D,L,C,Cabs,u,Nu u,RR,Bk u,h u)` | 固定 `x,i,u`，位于同一 eventual prefix | OneMap、`htMap<=h`、word main inequality | `linkDIV_at_words` 中 `P.wordFacts ... u` | source-exact word |
| II3 local | `LinkDIV_at (Fm.L x i) C Cabs CH` | `x>=M,i`，所有 word 共用 `C` | `WordFacts` 只拥有三项；`Compl3`、frame number、adm、RRFull 等各自拥有其项 | `linkDIVt_of_rows` | source-exact assembly |
| II3 family | `LinkDIVt Fm Cabs CH` | `M=max(...)` 在 `x,i` 之前选定 | `C=max(max C1 C3)(max C2 0)` | 应用 `LinkEta,DIVinN` 后成为 bundle 字段 `lD` | source-exact transformer |
| actual Mu | `LinkMu Fm` / eventual `NprimeMuR (Fm.L x i) C` | 同一 `eps,Fm` | `SlopesNF` 常数 `C1` | `hSN lG lMu` | source-exact alternate provider |
| joint | `GlobalTheoremInputs(Fm,Cabs,CH,C0)` | 完全相同的 `Fm` | bundle 自身不收费 | 被拆成 `lG,lS,lI,lD,lMu` | interface + actual use |
| final trace | `LinkGLOBAL ... -> ChainTied Fm ... x` | 一个合并门槛 | 见下一节 | `linkGLOBAL_of` 的最终 proof body | source-exact active trace consumer |

## A3 收费归属

`linkGLOBAL_of` 给出了实际可核查的最终常数：

```text
max Cd 0 + Cc + Cs + C1 + Cl + 6
```

- `lD : LinkDIV ...` 被多次投影给 lattice/frame 等消费者，但它的数值常数 `Cd` 只在最终式中以 `max Cd 0` 收取一次。
- `lMu : LinkMu Fm` 经 `hSN lG lMu` 产生 `C1`，最终式只收取一次 `C1`。
- `lS : LinkS Fm C0` 进入 `hFr`，贡献 family frame 门槛 `xF`；它没有在最终加法常数中再次收费。
- 多次使用 proposition 不等于多次收费。收费重复必须以最终常数/指数中的第二个出现为证，不能按投影次数计数。

这关闭了该最小链上的 A3 duplicate-charge 疑点，但不关闭其他 trace 分支的全局常数 provenance。

## 两个精确 terminal omission

### O1：II2 provider omission

`slope_bounds : BoundsMu` 是 II2 quotient metric / trace-dual / HN 路线的核心定理；本链所消费的 `LinkMu Fm` 则由 `linkMu_of_linkDIV` 调用另一条 `linkMu` 组装路线。两者之间没有源码调用边。因此：

```text
slope_bounds / BoundsMu  -X->  LinkMu Fm
```

在出现显式 adapter（包含同一 quotient metric、常数、阈值及 family 参数）之前，II2 四项收费不能并入 trace cluster，也不能声称已经由 `C1` 支付。

### O2：A4 reachability omission

A4 的机器切片记录 R2/R3/R4 的 VWin、every-character 和 RH 边，但不含 `LinkS`、`LinkDIV`、`LinkMu`、`GlobalTheoremInputs`、`LinkGLOBAL` 或 `ChainTied`。因此：

```text
eventual ChainTied  -X->  A4 VWin/everyCharacter/RH nodes
```

这不是“没搜到名字所以不存在”的全库断言，而是针对当前 A4 证书的精确 terminal boundary：现有活动切片没有记录这条 edge，F13 不能升级为 A4-closed。

## 方法论增量

本轮给出四条可迁移纪律：

1. family binding 必须展示局部对象键到 `FamP` 前缀的量词提升，而不能只比较结论公式。
2. transformer 的额外前提必须保留在边上；`LinkDIVt` 不是无条件 `LinkDIV`。
3. provider 身份由调用边确定；`BoundsMu` 与 `LinkMu` 的语义近似不足以建立所有权。
4. proposition 可被多个消费者复用，但 charge owner 由最终常数/指数出现次数决定。
