# ReplAI

Run your store's AI agent from a conversation. [ReplAI](https://replai.kg/en/) answers a store's
customers on WhatsApp, Instagram, Telegram and the store's website. This plugin connects the
ReplAI dashboard to your assistant: see who is waiting for a human reply, go through leads and
orders, update products and prices, fill the knowledge base, change the agent's instructions and
get a report for any period.

## What is inside

- One remote MCP server, `https://mcp.replai.kg/mcp`, with 47 tools.
- Seven skills, which the assistant picks up from your request:

| Skill | When it helps |
| --- | --- |
| `setup` | launch an agent from scratch or finish a half-configured one |
| `tune-agent` | change the agent's instructions, tone, limits or model |
| `knowledge` | fill the knowledge base, find questions the agent could not answer |
| `conversations` | see who is waiting, reply to a customer, check answer quality |
| `sales` | work with leads and orders |
| `catalog` | products, prices, stock and bulk edits |
| `report` | a report and a comparison of periods |

The plugin runs no code on your computer: it has no hooks, scripts or local servers.

## Getting started

You need a ReplAI account with a store: [sign up](https://platform.replai.kg/register).

1. Install the plugin. In Claude Code:

   ```text
   /plugin install replai --marketplace replai-saas/replai-plugins
   ```

2. Connect: in Claude Code type `/mcp`, pick `replai` and choose **Authenticate**; in Codex run
   `codex mcp login replai`.
3. Sign in to ReplAI and choose what the assistant may do: view the dashboard, change settings
   and data, message customers. It can never do more than you can in the dashboard.

Then ask, for example:

- "Show new leads and who is waiting for a human reply"
- "Which questions could the agent not answer this week? Suggest what to add to the knowledge base"
- "The agent must not promise discounts above 5%. Test it in the sandbox first"
- "Make a report for the last 30 days"

## Data and access

The plugin talks only to `mcp.replai.kg`, which belongs to ReplAI. Sign-in is OAuth in the
browser, so the plugin never sees your password and stores no keys.

- Your assistant receives the dashboard data you ask about. It can include customers' names,
  phone numbers, addresses and messages, and is then handled under the terms of your assistant's
  provider.
- Changes apply immediately and are recorded under your name. Messages go to real customers, so
  the skills ask you to approve the text first.
- ReplAI keeps a log of calls for 90 days: the name of the tool, the result and the duration,
  without the content of requests and responses.
- To disconnect, open **Claude & ChatGPT** in the ReplAI dashboard. Access ends at once.

[Documentation](https://replai.kg/en/docs/work/assistants/) ·
[Privacy Policy](https://replai.kg/en/legal/privacy/) ·
[Terms](https://replai.kg/legal/terms/) · support@replai.kg

---

## По-русски

Кабинет [ReplAI](https://replai.kg) в разговоре с ассистентом: кто ждёт ответа, новые заявки и
заказы, товары и цены, база знаний, инструкция агента и отчёт за период. Вход своим аккаунтом
ReplAI, права те же, что в кабинете; что можно ассистенту, вы выбираете при подключении и
отключаете в любой момент в разделе «Claude и ChatGPT».

Плагин обращается только к `mcp.replai.kg` и ничего не запускает на вашем компьютере. Как
подключить и что просить — в [документации](https://replai.kg/docs/work/assistants/).
