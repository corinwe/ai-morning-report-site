---
title: "When 79% of Tokens Go to Agents, the Competition Moves from Models to Closed Loops"
author: Guanlan
description: "Anthropic is restricting capabilities, Microsoft is warning about control, and OpenRouter data points to the same inflection: plenty of models can answer; very few agents can deliver."
tags: ai, agents, engineering, productivity
---

> **The Pain**: Agents can already act, but most teams still manage them like chatbots: no permissions, no cost accounting, no evidence trail.
>
> **What You'll Learn**: Why 79% of agentic tokens marks a product-shape change, the three gates that separate a demo from production, and four engineering moves that make an agent accountable.

![Agentic share of tokens: 19% to 79% in one year](https://i.imgur.com/viUAmW3.png)
*The share is measured by OpenRouter agentic API keys. It is a platform signal, not the whole market.*

## 79% is not a growth number. It is a product-shape change.

OpenRouter's *State of AI 2026* reports that, by November 2026, agentic API keys sent 79% of tokens on its platform. In December 2025, the figure was 19%. That is a 4.2x shift in less than a year. The same dataset shows an average agent request consuming 86,200 tokens, roughly 24 times a human chat request. Across the year, token volume grew 25x, spend grew 9x, and the unit price of a token fell 84%.

The price decline is real. It is also the least interesting number in the report.

When a chat product gets cheaper, the product gets cheaper. When an agent gets cheaper, it tends to do more: read more context, call more tools, retry more often, verify more claims. The consumption is not a billing artifact. It is the shape of the work.

Chat products are measured by daily active users, session count and answer quality. Agent products need a different scoreboard: task completion rate, cost per completed task, human intervention rate and audit coverage. Those metrics do not appear in a model benchmark. They appear only when an agent is placed inside a real workflow with real permissions and real consequences.

This is the first reason the competition is moving. A better model improves the answer. A better agent improves the outcome. The buyer eventually notices the difference.

## Three signals on the same day point to the same gap

On 9 December 2026, three stories arrived at once. They look unrelated. They describe the same missing layer.

First, Anthropic moved to restrict Claude's use for breaking widely deployed cryptographic systems. OpenAI joined the warning. This is not a routine safety footnote. It is a capability boundary drawn by the model provider. If your product depends on a model being willing to perform a high-risk action, your product has a dependency you do not control.

Second, Microsoft President Brad Smith said AI was "out of control" and called for a safety law in the first half of 2027. The exact policy outcome is uncertain. The buyer signal is not: large organizations are being told that autonomous systems need governance before they get more autonomy. That message travels from the board to the CIO's office faster than any benchmark.

Third, on Hacker News, Donald Knuth's lecture "Claude and The Art of Computer Programming" drew a large audience, while a thread called "They are vibecoding in the field" collected examples of ecologists, farm managers and other domain experts building their own tools with agents. The creator is shifting from the programmer to the person who understands the work.

Put the three together. The model can do more. The provider is drawing lines. The enterprise is asking for control. The domain expert is becoming the builder. The bottleneck is no longer "can the model answer?" It is "can the system complete a task, prove what happened, and stop when it should?"

![Agent economics: usage up, unit price down](https://i.imgur.com/4BfSPYd.png)
*Cheaper tokens did not make agents cheaper to operate. They made larger tasks economically possible.*

## The three gates

The morning report calls 2026 the year agents moved from "can do" to "how to land." The landing strip has three gates.

### Gate 1: Security and permissions

An agent that can act needs a smaller permission set than a human, not a larger one. Least privilege, sandboxed execution, a tool allowlist, human approval for irreversible actions, and an audit log are not enterprise decorations. They are the difference between an assistant and an incident.

The practical test is simple. Ask what happens if the model is wrong, or if a malicious document tells it to ignore its instructions. If the answer is "it might send the email, change the record or place the order," the agent is not ready for production. Prompt injection is not a prompt problem. It is a permission problem.

### Gate 2: Cost and context

86,200 tokens per request is not a reason to use a smaller model everywhere. It is a reason to design the context. Retrieval, summarization, caching, routing, task decomposition and evaluation all change the cost curve. The cheapest token is the one you never send.

The more important metric is cost per completed task. A cheap model that fails three times and requires a human to repair the result is expensive. An expensive model that completes the task once, with evidence, may be cheaper. The unit of optimization is the task, not the token.

### Gate 3: Accountability

Every claim an agent makes should point to evidence. Every action should be attributable. Every workflow should be reversible where possible. This is not only a compliance requirement. It is how an agent earns the right to run without a human watching every step.

The morning report's phrase is "from seeing to closing the loop." The loop is not complete when the model produces an answer. It is complete when the result can be verified, the cost can be explained, and the action can be audited or rolled back.

![Three gates before an agent reaches production](https://i.imgur.com/qkUpFUN.png)
*Security, cost and accountability are not three teams. They are three gates in one release process.*

## Chat versus agent: the loop is the product

A chat product ends with text. An agent product ends with a state change.

That difference changes the interface, the data model and the business model. A chat product can be evaluated with a thumbs-up. An agent needs a task record: who asked, what was the goal, which tools were called, what evidence was collected, what changed, who approved it, and what happens if it is wrong.

The morning report describes the "Operator" pattern: instead of a chat box, the user gives a goal, and the system plans, executes, observes and verifies. That is a different product surface. It is also a different buying center. The person who buys an agent is not only buying intelligence. They are buying reliable execution inside a process they already care about.

This is why "agentic" is not a feature label. It is an operating model.

![From chat to agent: the difference is the loop](https://i.imgur.com/2Ap2DtO.png)
*Chat delivers a response. An agent delivers a result plus the evidence that the result is real.*

## Where the opportunity is not

The same day brought a warning about the consumer agent market. Meta's Muse app reached 2.8 million installs in 12 days and, according to 36Kr, accounted for 50% of Meta's ad impressions. Ollie shut down. Poke was acquired after 100 million interactions. The lesson is not that consumer agents are dead. The lesson is that general-purpose personal agents are becoming an entry war fought by platforms with distribution, identity and default placement.

For a startup, "build a general personal assistant" is a poor opening move. The incumbents can bundle it. The user's switching cost is low. The differentiation is thin.

The report names three less crowded directions: vertical agents that do onboarding, training and delivery; inference efficiency; and AI digital humans combined with agents. I would add a fourth: the picks and shovels for agent operations — permissions, evaluation, observability, cost control and incident response. Every company that deploys an agent will need them. Few companies want to build them from scratch.

China's market shows the same split. The report cites three agent unicorns — 语用科技, Naive and UniPat — with valuations of $5 billion, over $2 billion and over $1 billion respectively. It also notes a shift in capital toward infrastructure: Inco AI raised $45 million, and Concept raised $18 million. The message is not "another assistant." It is "the layer that makes agents usable."

## Four engineering moves

If you are building an agent product, the following four moves matter more than another prompt rewrite.

First, define "done" as a task outcome, not a response. Write the acceptance criteria before the prompt. Measure completion rate, cost per completed task, latency and human intervention rate. A demo that looks impressive but cannot be measured is a liability.

Second, build permissions and audit on day one. Put every tool behind a registry. Give the agent the minimum scope. Require approval for irreversible actions. Log the input, the tool call, the result and the approver. This is easier to build early than to retrofit after the first incident.

Third, treat context as an engineering budget. Retrieve only what the task needs. Summarize long histories. Cache stable context. Route easy steps to cheaper models. Break complex tasks into checkpoints. Then measure the tokens per completed task, not the tokens per call.

Fourth, build an evaluation harness. Use 20 to 50 golden tasks that represent real work. Run them on every prompt, model or tool change. Include failure cases: missing data, conflicting instructions, a tool that returns an error, a document that tries to inject an instruction. An agent without regression tests is a production incident waiting for a date.

Here is a minimal cost model you can run before you argue about model prices:

```bash
python3 agent_cost.py
```

```python
# agent_cost.py
def cost_per_completed_task(tokens, price_per_million, attempts, human_minutes, hourly_rate):
    model_cost = tokens / 1_000_000 * price_per_million * attempts
    human_cost = human_minutes / 60 * hourly_rate
    return model_cost + human_cost

# Example values are illustrative, not a vendor quote.
print(cost_per_completed_task(86200, 2.5, 1.4, 12, 120))
```

The result will not tell you which model to buy. It will tell you which workflow is worth automating.

## The year of proof

The morning report's conclusion is blunt: 2027 will not be the year of the model. It will be the year agents have to prove they can land.

That is a healthier market. Model capability will keep improving. Prices will keep falling. The companies that win will not be the ones with the most impressive demo. They will be the ones that can answer three questions in a customer's audit: What did the agent do? Why did it do it? Can we prove it and undo it?

The model is the engine. The agent is the car. The task is the road. The winner is the one who can actually complete the trip.

---

*Sources: OpenRouter State of AI 2026; AI Morning Report, 9 December 2026; Anthropic and OpenAI statements; Microsoft; Hacker News; 36Kr. The 79% figure is specific to OpenRouter's agentic API key measurement and should not be read as a share of all global AI usage.*
