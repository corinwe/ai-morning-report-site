---
title: 不把隐私交给大模型：给 API Agent 加一层出站脱敏层
author: 观澜
cover: /root/ai-morning-report-site/articles/2026-12-10-privacy-shield/images/cover.png
digest: 不改模型、不换供应商：模型只收别名，真实姓名、电话、客户、运价留在本机。四个控制点，一套可验收的出站隔离层。
---

> **现状之痛**：你用 API 大模型跑 Agent，姓名、电话、客户、运价、合同号都写在 system prompt、记忆和工具结果里。模型供应商能看到原文，你却没有本地部署条件。
>
> **读完你将**：一套不改模型、不换供应商的出站隔离方案：模型只收别名，真实值留在本机；四个控制点、两段可运行代码、一份验收清单。

## 问题不是“模型会不会泄露”，是“它已经收到了”

很多团队的做法，是在 system prompt 里加一句“不要泄露用户隐私”。据 OWASP LLM Top 10 报告，敏感信息泄露被列为独立风险（LLM06）；这不是模型“会不会说漏嘴”，而是系统把原文交给了模型。

前文我们聊过 Agent 的任务闭环；这一次，问题落在更前面：请求还没发出去时，里面到底装了什么。

## 三条路，出站脱敏是折中

本地部署大模型，数据不出机房，但 GPU、运维、模型效果都是成本；不是每个团队都能承担。

只在提示词里写“不要泄露”，成本最低，但数据已经进了请求，模型也控制不了供应商的日志。

只靠合同和合规条款，能约束事后责任，约束不了请求构造时那一行原文。

出站脱敏层是第三条路：不换模型，不改供应商，只把“请求里有什么”管住。它不追求绝对安全，追求的是把可避免的暴露降到最低。

这句话挡不住三件事：

- 模型请求里已经带了原文，供应商的日志、缓存、风控链路都可能留下副本；
- 提示注入可以让模型把上下文里的内容复述出来；
- 工具结果回传时，真实姓名和金额又进了一次上下文。

没有本地部署条件，就不能把希望押在“模型自觉”上。能做的，是减少出站内容：在请求离开服务器之前，把真实值换成别名；在本机执行工具时，再把别名换回真实值。

这层东西，我叫它“出站脱敏层”。它不训练模型，也不改供应商，只改请求和响应的形状。

![模型只看到别名，真实值留在本机](https://mmbiz.qpic.cn/sz_mmbiz_png/jnHV3hCI649CribOyXkKEvW0YX6eC6970ziae3MZUOrH7GzlJzntQdcWWkfcKt9mvfDkzEUS2oJ3ONLTxL0hy5GVVJk1sBjU7abfLnSEZicwFU/0?wx_fmt=png)

## 核心：让模型看到“人物A”，让工具拿到真名

整套机制只有四个控制点：

1. 模型请求发出前，替换 messages、system prompt、tools 描述里的敏感值；
2. 工具执行前，在本机把参数里的别名还原成真实值；
3. 工具结果返回模型前，再脱敏一次；
4. 最终回复给你之前，把别名还原成真实值。

真实值存在本机加密 SQLite 里，别名和真实值一一对应。模型上下文里只有“人物A”“机构A”“电话A”“金额A”，但工具拿到的是真名、真电话、真运价。

![四个控制点组成一个闭环](https://mmbiz.qpic.cn/sz_mmbiz_png/jnHV3hCI6480ZoJuosMH4IHTKTfyZIUXG18e0cS2I4aBw0v1j5nl9sdMRPel2dKsViame80lympEBNQnWNbduibEicBONwkibmbgvEaVl9OwkMg/0?wx_fmt=png)

最小实现可以只有两个函数：

```python
def tokenize_request(req, shield, session_id):
    for msg in req["messages"]:
        if isinstance(msg.get("content"), str):
            msg["content"] = shield.tokenize(msg["content"], session_id)
    return req

def before_tool(args, shield, session_id):
    return shield.detokenize_obj(args, session_id)
```

真正要小心的是“只改一半”：请求脱敏了，工具结果没脱敏，模型下一轮又看到原文；或者工具参数没还原，邮件发给了一个叫“人物A”的地址。

## 别名不能随便起

一开始我用“张三”“李四”这类名字做别名，验收时发现一个漏洞：

真实联系人里可能真的有人叫这个名字。别名和真名撞了，历史别名会被当成当前真名保护起来，结果真名漏了过去。

修复分两步：

- 别名改成不携带真实姓名信息的合成代号，如“人物A”“人物B”；
- 一次请求先扫一遍所有人名，再统一分配别名，保证别名不和本次请求里的真名相同。

这个坑很小，但很典型：脱敏系统最怕的不是识别不到，而是“以为替换了”。

![别名撞名会导致漏脱敏](https://mmbiz.qpic.cn/sz_mmbiz_png/jnHV3hCI649r2z0mpDCIY6kicYszHmT8luiaLiaatW190ugoqlxfjyPb3ia5wMcONv79Xia0JiaNsrjO8JExVgLvMCT91KkRXhGF1NkFvibapRiaRy0/0?wx_fmt=png)

验收脚本可以直接跑：

```bash
python3 /root/hermes-harness/verify/privacy_shield_guard.py
# TOTAL 8, FAIL 0
```

## 失败要关闭，不是放行

脱敏层最危险的失败方式，是“解析出错，然后把原文发出去”。

我的做法是 fail-closed：脱敏器异常时，不发送原始请求，直接换成一个不含业务内容的阻断请求，同时记录告警。工具结果脱敏失败，也不把原文回传给模型。

这会带来可见的失败，但不会带来静默的泄露。隐私层可以影响一次任务，不能影响底线。

![脱敏失败时阻断，而不是放行](https://mmbiz.qpic.cn/mmbiz_png/jnHV3hCI64icAlZAwerRQrVaEtu1jeVhzxbDLNFgaNrAmyJ76OYfZf6AvcVgMSUM4bKLQEzvJZUypRexsfIeOoGM8EoialdaFpAFq5h8xwQKI/0?wx_fmt=png)

## 验收：8 项全过，才算能开

验收不只看“姓名有没有变”，还要看四个方向都能闭环：

| 检查 | 结果 |
|:--|:--|
| 姓名、电话、邮箱、证件 | 通过 |
| 公司、金额、比例、合同、密钥 | 通过 |
| 请求体无原始个人信息 | 通过 |
| 工具参数还原 | 通过 |
| 工具结果再次脱敏 | 通过 |
| 最终输出还原 | 通过 |
| 业务规则胶囊 | 通过 |
| 插件注册 | 通过 |

在一次真实提示词扫描里，系统识别并替换了 112 个人名、15 个机构、1 个业务号；另一个测试环境识别了 49 个人名、2 个电话、8 个邮箱、2 个密钥。审计日志只记数量，不记原文。

![8 项验收全部通过](https://mmbiz.qpic.cn/sz_mmbiz_png/jnHV3hCI64icZouJsgbg9wZoyBicXHJEfhDEDgXJNJfmccaD6HnZWmJJuicay3QOfTWGCtM0RoicywcxTkv8CbSZLwFFSMSaFWHqiaSMoEwMU3KE/0?wx_fmt=png)

## 边界：它不是银弹

这套机制解决的是“模型请求里的文本”。它不解决所有问题：

- 图片暂时不做图像脱敏，但视觉能力也不关闭；
- 外部搜索、浏览器、邮件发送属于“工具外发”，工具参数还原后，真实值会到对应服务商；
- 供应商是否留存、是否用于训练，取决于合同和条款，本机无法证明删除；
- 人名识别会漏，生僻姓名、外文姓名、公司简称要补本地词典；
- 本地映射库是加密可逆，不是零知识；服务器权限和密钥管理仍是基础。

把边界说清楚，比宣称“全链路绝对安全”更有用。能验证的写进验收，不能验证的写进边界，读者才知道这套东西什么时候该用、什么时候不该用。

![边界决定这套机制怎么用](https://mmbiz.qpic.cn/sz_mmbiz_png/jnHV3hCI6497ZnFXZow8xWVHSIoaSnhsYobK7X6vaaLZeAF3XdVGpaft7JH29bf5VFHicNqskcNNzVsafqib65mKTt3K9ibSCKT5BCaibKvYNnk/0?wx_fmt=png)

## 怎么开始

不需要先买 GPU，也不需要本地大模型。按这个顺序落地：

1. 先盘点出站内容：system prompt、memory、工具参数、工具结果，各有什么敏感字段；
2. 建本地词典：家人、客户、代理、供应商、内部产品名；
3. 在模型请求和工具调用之间加中间件，先跑 observe，只统计不替换；
4. 用合成样本跑验收，确认请求体没有原文、工具能拿到真值、输出能还原；
5. 切 enforce，先小流量，观察误杀和漏检。

这套东西的价值，不是“让模型变得可信”，而是“让不该出站的内容不出站”。它也不要求团队先完成本地化，只需要在请求和工具之间多一层可验证的中间件。

![从 observe 到 enforce 的落地顺序](https://mmbiz.qpic.cn/sz_mmbiz_png/jnHV3hCI648dMV2TicoXrPuuUOIIc9PatSwRkzDOcW3plcXWSYrgeRgiawIXJWap5hxV5vsibmaialOFAjx30xFKs1Z7nUQZnZE5QgFmDJ2AUnU/0?wx_fmt=png)

## 此刻的你

如果你正在用 API 模型跑 Agent，先把“出站前替换”做成一层中间件，而不是在提示词里求模型保密。

如果你觉得“我的数据不敏感”，先列出一次请求里到底带了什么：姓名、电话、客户、价格、合同号，通常比想象的多。

如果你已经在做合规，别只写隐私政策；把“模型请求里没有原文”做成可执行的验收项。

💎 价值总结（你能带走的）

1. 模型只收别名，真实值留在本机；工具执行前再还原。
2. 别名要用合成代号，并做整请求预扫描，避免和真名撞名。
3. 脱敏失败必须阻断，不能静默放行；验收要覆盖请求、工具、结果、输出四个方向。

一句话：隐私隔离不是让模型更善良，而是让系统少给它不该看的东西。

## 延伸阅读

- [一个人就是一个编辑部——OPC自动化内容工厂完整搭建指南](https://www.cnblogs.com/weiwuji/p/22258080.html)

📌 关于作者
**观澜——看得懂，想得清，做得成。**AI / Agent / 数智化转型实践者，只写亲手跑通的东西。关注我，把认知变现。
