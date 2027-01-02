# 量化金融工作论文

2026 年 12 月 · STR-001 至 STR-003、MATH-001 为第三版审阅稿，STR-004 至 STR-006 为 V1。2027 年 1 月 · STR-007 为 V1.2，STR-008 为 V2.1，STR-009 为 V1，MATH-002 至 MATH-004 为 V1，MACRO-001 为 V1.0

| 编号 | 论文 | 正文主题 | 摘要 |
|---|---|---|---|
| STR-001 | [自适应趋势质量与动态金字塔加仓策略](strategies/STR-001/report.md) | 上涨路径、横截面评分、动态加减仓 | [摘要](strategies/STR-001/README.md) |
| STR-002 | [三周期趋势选币与结构边界交易](strategies/STR-002/report.md) | 方向、边界、确认与净赔率 | [摘要](strategies/STR-002/README.md) |
| STR-003 | [香农的魔鬼与固定比例再平衡：BTC 和现金组合的财富分解](strategies/STR-003/report.md) | 恒定混合、财富路径、夏普与执行成本 | [摘要](strategies/STR-003/README.md) |
| STR-004 | [DEX–CEX 跨市场套利的结算风险与执行结构](strategies/STR-004/report.md) | 现货搬运、永续对冲、借币卖出与跨链结算 | [摘要](strategies/STR-004/README.md) |
| STR-005 | [流动性扫荡后的反转与突破延续：基于 NQ 期货开盘价格路径与 iFVG 的事件研究设计](strategies/STR-005/report.md) | NQ 开盘路径、反转与突破延续、iFVG 事件研究设计 | [摘要](strategies/STR-005/README.md) |
| STR-006 | [深度解析｜如何从零构建一套高频交易系统（HFT）· 图解版](strategies/STR-006/report.md) | 行情处理、订单生命周期、实盘校准与挂单决策 | [摘要](strategies/STR-006/README.md) |
| STR-007 | [做市如何成为金融业最大的赚钱机器](strategies/STR-007/report.md) | 逆向选择、订单流毒性、队列与撤单决策 | [摘要](strategies/STR-007/README.md) |
| STR-008 | [高频交易系统的确定性回放与跨交易所做市：库存控制、对冲成本及延迟价值](strategies/STR-008/report.md) | 确定性回放、库存偏移、跨所对冲与延迟价值 | [摘要](strategies/STR-008/README.md) |
| STR-009 | [如何用 AI 搭建一个人的对冲基金（完整系统）](strategies/STR-009/report.md) | 策略搜索、选择偏差、留出集与模拟交易风控 | [摘要](strategies/STR-009/README.md) |
| MATH-001 | [量化交易的数学基础：从单笔期望到策略优势的统计识别](math/MATH-001/report.md) | 交易期望、统计证据、执行与风险预算 | [摘要](math/MATH-001/README.md) |
| MATH-002 | [从正期望到长期生存：基于凯利公式、蒙特卡洛模拟与回撤约束的动态仓位管理研究](math/MATH-002/report.md) | 凯利公式、分档误判、亏损聚集与回撤约束 | [摘要](math/MATH-002/README.md) |
| MATH-003 | [2027 年，如何学会量化金融，快到让人怀疑自己在犯法？](math/MATH-003/report.md) | 回测夏普比率达到 2，究竟有多少证据？ | [摘要](math/MATH-003/README.md) |
| MATH-004 | [连续亏损何时构成策略失效的证据？](math/MATH-004/report.md) | 游程概率、序贯变点检测与样本外风险 | [摘要](math/MATH-004/README.md) |
| MACRO-001 | [标普 500 到 8,300 点，需要多少盈利？](macro/MACRO-001/report.md) | 美国利率、指数盈利与 AI 资本开支 | [摘要](macro/MACRO-001/README.md) |

## 阅读范围

各篇独立讨论原问题、交易机制和模型假设。前三篇的附录使用 Binance BTCUSDT 现货 2021—2025 年的公开行情，检验范围以各篇所列策略版本为准。MATH-001 附录提供精确概率与近似样本量对照。MATH-002 使用合成路径检验分档仓位的增长与回撤。MATH-003 用次序统计量和高斯模拟检验回测冠军的选择偏差与样本外表现。MATH-004 比较连亏规则与累计和检验的误报率和检出率，并分析比特币均线策略的样本外亏损。

候选规则、示意数字、原帖报告数据和本次计算分别标注。正文方案的全部规则与多资产效果仍需独立检验。 [Binance 公开市场档案](https://github.com/binance/binance-public-data)
