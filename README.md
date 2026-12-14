# Плагин ReplAI для Claude и ChatGPT

Кабинет [ReplAI](https://replai.kg) в разговоре с ассистентом: кто ждёт ответа, новые заявки и
заказы, товары и цены, база знаний, настройки AI-агента и отчёт за период.

Внутри — адрес сервера `https://mcp.replai.kg/mcp` (47 инструментов) и семь навыков, которые
подсказывают ассистенту порядок действий.

| Навык | Когда нужен |
| --- | --- |
| `setup` | запустить агента с нуля или довести до рабочего состояния |
| `tune-agent` | поменять инструкцию, тон, запреты, модель |
| `knowledge` | наполнить базу знаний, найти вопросы без ответа |
| `conversations` | кто ждёт, ответить клиенту, проверить качество |
| `sales` | заявки и заказы: стадии, статусы, кому звонить |
| `catalog` | товары, цены, остатки, массовые правки |
| `report` | отчёт и сравнение периодов |

## Установка

**Claude Code**

```sh
claude plugin marketplace add replai-saas/replai-plugins
claude plugin install replai@replai
```

Затем в Claude Code — `/mcp` → `replai` → войти.

**Codex**

```sh
codex plugin marketplace add replai-saas/replai-plugins
codex plugin add replai@replai
codex mcp login replai
```

**Claude и ChatGPT на сайте** подключаются без плагина, по адресу `https://mcp.replai.kg/mcp`.
Шаги — в кабинете, раздел «Claude и ChatGPT», и в [документации](https://replai.kg/docs/work/assistants/).

## Доступ

Вход — своим аккаунтом ReplAI, права те же, что в кабинете. При подключении выбирают, что можно
ассистенту: смотреть, менять, писать клиентам. Отключить его можно в любой момент в том же
разделе кабинета.

## Разработка

```sh
python3 tests/check.py      # навыки называют только живые инструменты, версии совпадают
claude plugin validate .    # манифесты
python3 scripts/pack.py     # ZIP для каталога ChatGPT, в dist/
```

Список инструментов проверка читает из соседней папки `replai-mcp`. Новая версия меняется в трёх
местах: `.claude-plugin/marketplace.json` и оба `plugin.json` в `plugins/replai`.

README и карточка внутри `plugins/replai` — на английском: их показывают каталоги Claude и ChatGPT.
Тест-кейсы для проверяющих лежат в `.codex-plugin/plugin.json`.

## Лицензия

[MIT](LICENSE) — на плагин: навыки и манифесты. Сам сервис ReplAI работает по
[условиям использования](https://replai.kg/legal/terms/).
