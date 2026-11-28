# A8 EndToEndFailureDAGAudit：活动脊柱失败/回退无环图

## 0. 审计口径

本轮只审计 A4 活动脊柱以及 A1、A5、A7、II3、II4、III2 已经给出精确见证的分支；不扫描整棵导入树，也不宣称 RH 证明完成。机器真源是 `rh-end-to-end-failure-dag-a8.json`，结论强度为 `completion_claim = NONE`。

三个状态的含义严格分开：

- `excluded`：该失败叙事本身是无效推理，或该候选供应者已被活动消费者证据排除；它不是备用数学证明。
- `fallback`：原包装器不能承担所声称的数学信用，但存在独立、实质的供应者继续供给同一 consumer。
- `open`：缺少连接证书或全局普查；不得把“计划做一次审计”写成数学 fallback。

`uncovered` 也逐行显式记录。这里它表示当前活动范围内尚无可验证供应路线，而不是“可能以后自动消失”。

## 1. 已确认的数学 fallback

| 失败 | 被否定的信用 | 实质 fallback | consumer | 依赖方向 |
|---|---|---|---|---|
| F08 | `field_of_starFull_alt` 额外承担 LLC/converse/exhaustion | `pairU_of_star_alt H` | `C_PAIRU` | `D_STAR_ALT -> K_PAIRU_DIRECT -> C_PAIRU` |
| F09 | `carU_of_finite_gl_recT` 额外承担 finite-GL/LLC | 原始 `CarUAlt h` | `C_CARU` | `D_CARU_ALT -> K_CARU_DIRECT -> C_CARU` |
| F10 | W5/W6 的被忽略 `O` 前提承担证明信用 | 包装器内部实际调用的供应者 | `C_ANALYTIC` | `D_INTERNAL_W5/W6 -> K_INTERNAL_SUPPLIERS -> C_ANALYTIC` |

这三条 fallback 都先于 consumer，且 consumer 只向最终汇合点前进；图中不存在 `consumer -> fallback` 的反向边。W2/W4 的 fallback 不是新定理，而是删去空壳后暴露出的真实输入，因此只保留真实输入所具有的证明强度。

## 2. 明确排除的错误路线

F01 排除“导入即活动可达”；F06 排除“没有文本投影即字段死亡”；F07 排除从 `UnusedSlot72=True := trivial` 获得 simple-pole 信用；F11 排除用 inactive `third_descent_inequality` 改善活动预算；F12 排除仅凭同名替换 II2/II3/II4 frame；F15 排除“两个 Landau 路线并存即循环”的推理。

这些行没有 fallback，因为它们是在删除错误信用或错误诊断。把它们标成 fallback 会混淆“否证一条推理”和“提供另一条数学供应链”。

## 3. 当前未覆盖集合

机器表显式给出的 `uncovered = true` 集合为：

- F02：源定理到已检查编译后代的 artifact join，待 A6。
- F03：A1 的 E03 `vwin_of_row`，缺 row/PChar/window/401/cost/evidence 联结。
- F04：常数是否在 row、cover、character 之后选择，待 A2。
- F05：活动后代是否重复收取同一 defect，待 A3。
- F13：II2/II3/II4 全活动族的 typed provider-to-consumer binding。
- F14：actual consumer 已定位为逐行 `covol := hL3 ... i`，与 `miStar`
  分立且无直接 L3 求和；仍缺跨 cover/tower 的公共 determinant line、
  `m(X)`、归一化、joint energy、terminal estimate 与 charge owner。
- F16：活动切片以外 fallback 是否反向导入自身下游 consumer；需全局 fallback import census。

因此本轮没有把 failure DAG 的局部无环性外推成全库无环性。尤其 F16 保留为 OPEN，正是为了防止“没扫描到环”等同于“全局无环”。

## 4. DAG 结论

对机器表全部边做拓扑检查，预期且实际要求：

1. `cycle_detected = false`；
2. 每个 `fallback` 状态必须解析到存在的 fallback 节点；
3. fallback 的 consumer 不得存在回到该 fallback 的可达路径；
4. 每个失败必须显式填写 `uncovered`；
5. 至少保留一个 `open + uncovered`，否则在 `full_census=false` 下属于虚假闭合；
6. `completion_claim` 必须保持 `NONE`。

局部 DAG 的汇合结构为：真实输入进入三个 fallback，分别供给 `C_PAIRU`、`C_CARU`、`C_ANALYTIC`，再单向供给 `C_RH`；定量侧由 `C_TRACE/C_GEOM/C_VWIN -> C_CHAR -> C_RH`。开放失败不伪造供应边，因此不会通过“计划证书”人为闭环。

## 5. 方法论提炼

本轮可转移的方法不是一个结论，而是 failure/fallback 的类型纪律：

- **信用剥离**：thin adapter 的空壳信用与底层实质输入分开记账。
- **失败类型化**：无效推理用 `excluded`，实质替代用 `fallback`，缺证书用 `open`。
- **消费者定向**：fallback 必须声明唯一 consumer，并通过反向可达检查禁止自食循环。
- **局部诚实性**：活动切片无环只证明局部无环；全树未普查必须保留 uncovered frontier。
- **证书不可冒充路线**：A2/A3/A6 等审计动作只可成为 `next_certificate`，不可成为数学 fallback。

这套类型纪律可继续用于后续 RH 整理，也可在未来超越数论工具链成熟度评估中防止把接口重命名、审计计划或循环包装误认成新数学输入。
