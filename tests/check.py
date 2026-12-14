#!/usr/bin/env python3
"""Проверка плагина: манифесты согласованы, навыки называют только живые инструменты.

Список инструментов берётся из соседнего replai-mcp; его нет рядом — эта часть
пропускается. Запуск: python3 tests/check.py [путь к replai-mcp]
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
PLUGIN = ROOT / 'plugins' / 'replai'
MCP = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT.parent / 'replai-mcp'
problems: list[str] = []


def load(path: pathlib.Path) -> dict:
    return json.loads(path.read_text())


claude, codex = load(PLUGIN / '.claude-plugin/plugin.json'), load(PLUGIN / '.codex-plugin/plugin.json')
listed = load(ROOT / '.claude-plugin/marketplace.json')['plugins'][0]
if len({claude['version'], codex['version'], listed['version']}) != 1:
    problems.append('версии в манифестах расходятся')
if not (PLUGIN / codex['interface']['logo']).is_file():
    problems.append('нет логотипа')

# Требования каталогов: без этого порталы не примут заявку.
card, openai = codex['interface'], codex['extensions']['com.openai']
russian = openai['publication']['translations']['ru-RU']
for what, text, limit in [
    ('displayName', card['displayName'], 30), ('shortDescription', card['shortDescription'], 30),
    ('longDescription', card['longDescription'], 4000), ('subtitle ru-RU', russian['subtitle'], 30),
    ('description ru-RU', russian['description'], 4000), *(('defaultPrompt', p, 128) for p in card['defaultPrompt']),
    *(('capabilities', c, 120) for c in card['capabilities']),
]:
    if len(text) > limit:
        problems.append(f'{what}: {len(text)} символов из {limit}')
cases = openai['review']['test_cases']
if (len(cases['positive']), len(cases['negative'])) != (5, 3):
    problems.append('тест-кейсов должно быть 5 положительных и 3 отрицательных')
if len(re.sub(r'```.*?```', '', (PLUGIN / 'README.md').read_text(), flags=re.S).split()) < 40:
    problems.append('README плагина короче 40 слов')
if not (PLUGIN / 'LICENSE').is_file() or not claude.get('license') == codex.get('license'):
    problems.append('лицензия: нет файла LICENSE или манифесты расходятся')

tools = set()
for source in (MCP / 'internal/transport/mcp').glob('*.go'):
    tools |= set(re.findall(r'\bname: "([a-z_]+)"', source.read_text()))

# Имена в обратных кавычках, похожие на инструмент: глагол и существительное.
VERBS = 'get|list|update|edit|create|add|delete|save|bulk|pull|test|reset|reindex|mute|unmute|mark|send|set'
for skill in sorted(PLUGIN.glob('skills/*/SKILL.md')):
    text, name = skill.read_text(), skill.parent.name
    head = re.match(r'---\nname: (.+)\ndescription: (.+)\n---\n', text)
    if not head or head[1] != name:
        problems.append(f'{name}: шапка не name + description')
    elif len(head[2]) > 1024:
        problems.append(f'{name}: описание длиннее 1024 символов')
    for used in re.findall(rf'`((?:{VERBS})_[a-z_]+)`', text):
        if tools and used not in tools:
            problems.append(f'{name}: нет инструмента {used}')
    for target in re.findall(r'навык `([a-z-]+)`', text):
        if not (PLUGIN / 'skills' / target).is_dir():
            problems.append(f'{name}: нет навыка {target}')

for case in cases['positive']:
    for used in case['tools_triggered'].split(', '):
        if tools and used not in tools:
            problems.append(f'тест-кейс: нет инструмента {used}')

print('\n'.join(problems) or f'ок: инструментов {len(tools) or "— replai-mcp рядом нет"}')
sys.exit(bool(problems))
