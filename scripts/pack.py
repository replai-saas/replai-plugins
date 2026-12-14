#!/usr/bin/env python3
"""ZIP плагина для каталога ChatGPT: python3 scripts/pack.py [адрес видео для проверяющих]

Портал требует описать вход в .mcp.json, а проверка каталога Claude такого поля
не знает. Поэтому в репозитории его нет: дописывается только в архив.
"""
import json
import pathlib
import sys
import zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
PLUGIN = ROOT / 'plugins' / 'replai'

mcp = json.loads((PLUGIN / '.mcp.json').read_text())
server = mcp['mcpServers']['replai']
origin = server['url'].removesuffix('/mcp')
server['extensions'] = {'com.openai': {'auth': {
    'type': 'oauth',
    'authorizationUrl': f'{origin}/oauth/authorize',
    'tokenUrl': f'{origin}/oauth/token',
    'registrationUrl': f'{origin}/oauth/register',
    'client': {'mode': 'dcr'},
}}}
card = json.loads((PLUGIN / '.codex-plugin/plugin.json').read_text())
if len(sys.argv) > 1:
    card['extensions']['com.openai']['review']['demo_recording_url'] = sys.argv[1]
replaced = {'.mcp.json': mcp, '.codex-plugin/plugin.json': card}

out = ROOT / 'dist' / f'replai-{card["version"]}.zip'
out.parent.mkdir(exist_ok=True)
with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as archive:
    for path in sorted(p for p in PLUGIN.rglob('*') if p.is_file()):
        name = path.relative_to(PLUGIN).as_posix()
        if name.startswith('.claude-plugin/') or path.name == '.DS_Store':
            continue
        if name in replaced:
            archive.writestr(name, json.dumps(replaced[name], ensure_ascii=False, indent=2) + '\n')
        else:
            archive.write(path, name)
print(out.relative_to(ROOT), '' if len(sys.argv) > 1 else '— без видео: для отправки на проверку оно обязательно')
