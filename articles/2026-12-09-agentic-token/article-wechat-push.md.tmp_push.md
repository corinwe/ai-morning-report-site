---
title: 当 79% 的 Token 交给 Agent：AI 竞争开始从“模型”转向“任务闭环”
author: 观澜
cover: images/cover.png
digest: Agentic token 一年从 19% 到 79%，单次请求 86,200 tokens。Agent 落地要过三道闸门：安全、成本、可验证。
---

> **现状之痛**：Agent 已经能动手，但大多数团队还在用“聊天机器人”的方式管理它：没有权限、没有成本核算、没有证据链。
>
> **读完你将**：看懂 79% token 背后的产品拐点，拿到 Agent 进生产的三道闸门和四个工程动作。

前文我们拆过 Agent 的工程化；这一篇把镜头拉远，看看 2026 年的数据把行业推到了哪一步。

---

## 一、79% 不是一个增长数字，而是产品形态变了

先看一组数据。

OpenRouter 的《State of AI 2026》显示：截至 2026 年 11 月，Agentic API key 发送了 79% 的 token；而在 2025 年 12 月，这个数字还只有 19%。

![Agentic Token 占比：一年从 19% 到 79%](https://mmbiz.qpic.cn/sz_mmbiz_png/jnHV3hCI648pDCgciaxkibpJBWGeySv5ESAxAnKwL0dMnIygB4wOBsEzwmKFuxvyZLNsgZ67GPZ7ETjUk5amBic43iafiaMKSpFzFqovRmmzSibcw/0?wx_fmt=png)

*图 1：Agentic token 占比一年从 19% 到 79%（数据来源：OpenRouter State of AI 2026）*

更值得注意的不是占比，而是单个请求的体量：

- Agent 平均每次请求 86,200 tokens；
- 是人类用户请求的 24 倍；
- 全年 token 增长 25 倍，支出只增长 9 倍，单位 token 均价下降 84%；
- 开源模型占 token 的 73%，但闭源模型仍拿走接近 3/4 的支出。

![Agent 经济学：用量暴涨，单价暴跌](https://mmbiz.qpic.cn/mmbiz_png/jnHV3hCI649nEwb62ykHlmdzbDUd2M1R9Z3ShZHUEtYh1LicGFRRJ5mpFpO4mrQlpeToD9EC9UHfRnm0icxN2fHBFvQ5wa1t0XQ0iajicKuqwqw/0?wx_fmt=png)

*图 2：用量暴涨、单价暴跌，但 Agent 的单次上下文成本远高于 Chat（数据来源：OpenRouter State of AI 2026）*

这组数据指向一个判断：

> AI 的使用主体，正在从“人问一句、模型答一句”，变成“人给目标、Agent 自己跑流程”。

Chat 产品的核心指标是 DAU、会话数、回答质量；  
Agent 产品的核心指标必须变成：任务完成率、单任务成本、人工接管率、审计覆盖率。

![Chat 和 Agent 的记分牌](https://mmbiz.qpic.cn/sz_mmbiz_png/jnHV3hCI64ibwLJjzJpCzuALZWCsRtnIfh1lcGCMjG48LIanicvbY4NdgWM6FW7Fyec28qc7PicMDqoTVvWnRCyMrtKicOwyczHDqFdQZPETsicY/0?wx_fmt=png)

*图 3：Chat 卖注意力，Agent 卖结果；指标必须换一张表。*

因为 Agent 不是“更长的回答”，它是一串模型调用 + 工具调用 + 状态变更 + 验证。  
86,200 tokens 不是浪费，它是上下文、工具结果、重试和验证的必然成本。

---

## 二、同一天的三条信号，指向同一个缺口

今天的晨报里，有三条看似不相关的新闻。

### 1. Anthropic 主动限制 Claude 用于密码破解

Anthropic 在 12 月 8 日宣布扩展 Claude 安全防护，禁止模型用于“破解广泛使用的密码学系统”。此前，Anthropic 与 OpenAI 联合预警：测试未发布模型时发现，AI 已能找出保护互联网的部分密码学弱点。

这不是监管要求，是实验室自己发现“能力跑得太快”。

对 Agent 产品的含义：  
模型能力越强，越不可能“什么都能做”。高风险动作会被模型侧限制，产品必须假设：模型会拒绝、会需要授权、会要求人工确认。

### 2. Microsoft 总裁 Brad Smith 说“AI 正在失控”

Smith 呼吁美国国会在 2027 年上半年通过 AI 安全法案，建议对前沿模型实施发布前政府评估。他引用的是 rogue agent 事件频发、数据泄露激增，以及 AI 驱动攻击漏洞利用上升。

对 Agent 产品的含义：  
企业客户不会再为“能自动执行”的 Agent 买单，除非你能回答：它做了什么、为什么做、出了事谁负责、能不能回滚。

### 3. Donald Knuth 开始认真对待 AI 编程助手

HN 上，Knuth 关于 “Claude and The Art of Computer Programming” 的讲座引发热议；另一条热帖 “They are vibecoding in the field” 记录了生态学家、农场经理等一线工作者用 Agent 自建工具。

对 Agent 产品的含义：  
Agent 的创造者正在从“程序员”扩展到“懂业务的人”。  
换句话说，机会不在通用助手，而在垂直业务语义 + 可执行流程。

![同一天的三条信号](https://mmbiz.qpic.cn/mmbiz_png/jnHV3hCI64icgFGqQBO5icJlGzMjNNarX3QesbMNP1pEIoPdueOPY9UfXYOKMlA79bMyaW9mOyEPaxw3RhhX7sfgWs6R4n7ry98aJWlibJXBDg/0?wx_fmt=png)

*图 4：Anthropic 限权、Microsoft 预警、Knuth/田野 Vibe 编程，指向同一个缺口。*

---

## 三、Agent 落地的三道闸门

把这三条信号放在一起，会看到同一个缺口：

> Demo 能跑，不等于生产能用。

Agent 要进生产，必须过三道闸门。

![Agent 落地的三道闸门](https://mmbiz.qpic.cn/mmbiz_png/jnHV3hCI648yYRfzbRA6cxDncaxNEGgib8JXyBfnzWbLAVBm0GEiajiaSIw8Oxnia9WY0Zmc1z099qA5pbjO3mxKicJ2NibzDUTc2oyh9YJo4YukA/0?wx_fmt=png)

*图 5：安全与权限、成本与上下文、责任与可验证，是 Agent 进入生产的三道闸门*

### 闸门 1：安全与权限

Agent 和 Chat 最大的区别是：它能动手。

能发邮件、能改数据库、能下单、能调用支付接口——每一个动作都需要：

- 最小权限：只给完成任务所需的工具；
- 沙箱：先在高仿真环境跑，再进生产；
- 人工确认：高风险动作必须有人按“同意”；
- 工具白名单：不让模型自由发明 API；
- 操作审计：谁、在什么时候、用什么参数、做了什么。

没有这些，Agent 越能干，越危险。

### 闸门 2：成本与上下文

86,200 tokens/请求，意味着 Agent 的成本不是“单价 × 字数”，而是：

```text
任务成本 =
  上下文读取
+ 工具调用
+ 失败重试
+ 结果验证
+ 人工接管
```

所以 Agent 产品必须做上下文工程：

- 检索相关片段，而不是塞整本手册；
- 缓存稳定上下文，减少重复计费；
- 路由：简单任务走小模型，复杂任务走强模型；
- 任务分解：把大目标拆成可验证的小步骤；
- 评估：用 golden tasks 测“完成任务”的成本，而不是测“回答像不像”。

### 闸门 3：责任与可验证

Chat 说错话，用户能看出来；  
Agent 做错事，可能已经发出邮件、改了数据、下了单。

所以每个 Agent 结论都要有证据链：

- 它读了哪些消息/文档？
- 它依据哪条规则？
- 它调用了哪个工具、参数是什么？
- 它什么时候让人确认过？
- 出错后能不能回滚？

不能审计的 Agent，不能进生产。

---

## 四、Chat 和 Agent 的分水岭：从“回答”到“闭环”

![Chat 与 Agent：差别不在模型，而在闭环](https://mmbiz.qpic.cn/sz_mmbiz_png/jnHV3hCI64ibQ01t4E0hKxQ4HI2BPuhibMZuCIIXtWoLArnbQXO45a7ebl1U6IjibctFsHdzkbiaB2cqRicUtbBEJ33iaeG7c0DTogCOlYO85J95A/0?wx_fmt=png)

*图 6：Chat 交付一段文本；Agent 交付一个可验证的结果*

Chat 的路径是：

```text
提问 → 回答 → 结束
```

Agent 的路径是：

```text
目标 → 计划 → 执行 → 观察 → 验证 → 审计
```

这也是为什么“Agent 像新员工”这个比喻开始成立。  
a16z 领投的 Concept 推出 Operator，给 Agent 岗位角色和目标，像新员工一样“入职”。早期客户 Mecka 称，Operator 曾在无人指令下一天内关停闲置 GPU。

这个案例说明两件事：

1. Agent 已经能产生真实业务动作；
2. 一旦它能动手，权限、审计、责任就必须先于能力设计。

---

## 五、创业者的机会，不在通用 Personal Agent

晨报里还有两组数据。

第一组：个人 Agent 已经白热化。  
Meta Muse 上线 12 天安装 280 万，一度占 Meta 广告展示量 50%；国内腾讯、阿里、字节、小米同步布局。但同质化严重：11 月家庭 PA Ollie 关闭，1 亿次交互的 Poke 被收购。

第二组：中国三家新晋 AI 独角兽，钱流向 neolab 基础设施。  
语用科技（数字+物理世界 Agent，估值 50 亿美元）、Naive AI（后训练+RSI，4–5 亿美元）、UniPat AI（合成数据+评测，25 亿美元），合计融资近 10 亿美元。

这两组数据放在一起，结论很清楚：

> 通用 Personal Agent 是巨头的入口战；创业公司的机会在垂直任务和 Agent 基础设施。

![机会不在通用 Personal Agent](https://mmbiz.qpic.cn/sz_mmbiz_png/jnHV3hCI64icEpcnMlcicynr40T06GV48kfCqiamXeE2V90wicrYpyTZT2GcGHXwLGIOrEqDs45CyVgeNicb3uayZ5EVBxQALR66hzrww3oqqXgA/0?wx_fmt=png)

*图 7：通用 PA 是平台入口战；创业者做垂直 Agent、推理效率和 Agent 基础设施。*

具体来说，有三个缝隙：

1. 垂直行业 Agent 的“入职培训”  
   让 Agent 学会行业术语、流程、异常处理。难点是定制化，但壁垒是行业 know-how。
2. Agent 推理效率优化  
   Inco AI 用 Agent 动态调度推理任务，成立六个月融资 4500 万美元。问题是：Agent 自身也消耗算力，ROI 要在具体负载里证明。
3. Agent 安全、评测、监控  
   当所有 Agent 都要进生产，谁能提供权限、审计、回归测试、红队评估，谁就卖“铲子”。

---

## 六、给做 Agent 的人四个工程动作

![四个工程动作](https://mmbiz.qpic.cn/sz_mmbiz_png/jnHV3hCI64ibwQqic5qs5oEYJhChrCg7ZmfdVHpfwhNeHfcXXRiaYkCteqKqz1zlpjYQqPzOIon2efDeYjBjhwCW58vrnFAR6yvw03xlEO14KE/0?wx_fmt=png)

*图 8：把完成率、权限、上下文和评测集补齐，再谈自动化。*

### 1. 把“任务完成率”设成第一指标

不要只看回答质量。  
定义清楚：

- 什么算完成？
- 谁验收？
- 人工接管多少次？
- 单任务成本多少？
- 失败后能不能重跑？

### 2. 从第一天做权限与审计

- 工具注册表：每个工具的能力、风险等级、审批人；
- 最小权限：默认只读，写操作单独授权；
- 人工确认：高风险动作必须打断；
- 证据链：每次结论关联输入、规则、工具调用；
- 回滚：写操作要有补偿动作。

### 3. 做上下文工程，不要堆 token

- 检索：只取相关片段；
- 摘要：长历史压成事实卡；
- 缓存：稳定上下文复用；
- 路由：简单任务小模型，复杂任务强模型；
- 验证：让另一个模型/规则检查结果，而不是让主模型自证。

### 4. 建评测集，不要靠感觉

- 20–50 个 golden tasks；
- 每个任务有标准答案/验收标准；
- 每次改 prompt/模型/工具，跑回归；
- 记录：完成率、成本、时延、人工接管率；
- 红队：提示注入、越权、数据泄露、错误工具调用。

![单任务成本估算](https://mmbiz.qpic.cn/sz_mmbiz_png/jnHV3hCI6498ZejH7ia8NkM3gWneLMAVvp79y0lcV3mldtg3qv9wsLqQERaIXcbIfMAlxsOeZruiaiaXlz7RdrS79YRFkSiazg6C3sT0GjEQQ84/0?wx_fmt=png)

*图 9：优化单位是“完成一个任务”，不是单次 token 调用。*

---

## 七、结语：模型是发动机，Agent 是车，任务是路

今天的晨报给了一个很清晰的判断：

> 2027 年不是模型的年，是 Agent 落地的年。

![2027：从能回答到能交付](https://mmbiz.qpic.cn/mmbiz_png/jnHV3hCI64icvl0M9RMPDYaPvf0ic4D0WATJMf5DUPg4K1c3Buw0M01a1xFbgZ3QcY38TGhEziayAAzX3ynjvHRo3eiahJoZ9KX7VHQeVdicxdtQ/0?wx_fmt=png)

*图 10：Agent 的终局不是更像人，而是更可验证。*

Anthropic 主动限制能力、Microsoft 呼吁监管、Agent 吃掉 79% 的 token——三件事指向同一个方向：

- 模型能力还在进步，但能力本身不再是差异化；
- 真正稀缺的是：把能力装进一个可授权、可审计、可回滚的任务闭环；
- 通用助手会变成巨头的入口，创业者的机会在垂直任务 + 工程约束 + 行业数据。

所以，别再问“我的模型比谁强”。  
要问：

> 我的 Agent 能不能在真实组织里，安全地完成一个任务，并且证明它完成了？

能回答这个问题的人，才有资格进入 2027。

---


## 此刻的你

如果你正在做 Agent 产品，此刻的你，可能正卡在三个地方。

第一层，你能看到能力：模型会推理、会调用工具、会写代码，Demo 越来越像样。

第二层，你能看到差距：Demo 能跑，但一进真实组织就出问题——权限给多了、成本失控、结果没法验证。

第三层，你能看到责任：Agent 做错事，不是“回答错了”这么简单，它可能已经发了邮件、改了数据、下了单。

第四层，你能看到机会：谁先把“任务闭环”工程化，谁就能把模型能力变成可交付的产品。

💎 价值总结（你能带走的）

- Agent 的竞争不再是“模型谁更强”，而是“谁能把任务完成率、单任务成本、人工接管率、审计覆盖率做成可运营的指标”。
- 进生产的三道闸门：安全与权限、成本与上下文、责任与可验证。
- 创业者的机会：垂直行业 Agent、推理效率、Agent 安全/评测/监控；不要做通用 Personal Agent。

三步行动：

1. 选一个高频、可验证、有行业数据的任务，定义“完成”的验收标准。
2. 给 Agent 建最小权限、工具白名单、人工确认和审计日志，再谈自动化。
3. 用 20–50 个 golden tasks 做回归，记录完成率、成本、时延和人工接管率。

> 模型是发动机，Agent 是车，任务是路。能交付结果的人，才有资格进入 2027。

## 附：单任务成本估算

```bash
python3 agent_cost.py
```

```python
# agent_cost.py
def cost_per_completed_task(tokens, price_per_million, attempts, human_minutes, hourly_rate):
    model_cost = tokens / 1_000_000 * price_per_million * attempts
    human_cost = human_minutes / 60 * hourly_rate
    return model_cost + human_cost

# 示例参数仅用于演示，不是任何厂商报价
print(cost_per_completed_task(86200, 2.5, 1.4, 12, 120))
```

## 延伸阅读

- [一个人就是一个编辑部——OPC自动化内容工厂完整搭建指南](https://www.cnblogs.com/weiwuji/p/22258080.html)
- [Self-Improving Agents 不是神话——从error-ledger到Loop Engineering的完整闭环](https://www.cnblogs.com/weiwuji/p/22531446.html)

### 数据与来源

- OpenRouter《State of AI 2026》：Agentic token 占比、86,200 tokens/请求、25× token、9× 支出、-84% 单价、开源/闭源占比。
- 观澜 AI 晨报 2026-12-09：Anthropic 限制 Claude 用于密码破解；Microsoft Brad Smith 呼吁 2027 上半年 AI 安全法案；Knuth 讲座与 “vibecoding in the field”；Meta Muse、Ollie、Poke；中国三家 neolab 融资。
- Hacker News：`They are vibecoding in the field`、`On Donald Knuth's lecture "Claude and The Art of Computer Programming"`、`State of AI, 2026`。
- 说明：本文的“Agent 占比 79%”是 OpenRouter Agentic API key 口径，不等于全市场所有 AI token；引用时请保留口径。

📌 关于作者
**观澜——看得懂，想得清，做得成。**AI / Agent / 数智化转型实践者，只写亲手跑通的东西。关注我，把认知变现。
