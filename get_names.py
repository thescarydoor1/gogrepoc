import json

from pathlib import Path

games: dict[str, dict] = {}
for path in Path('F:/GogInstallers/').glob('*'):
    if '!' not in str(path):
        games[path.name] = {}

with open('game_config.json', 'w') as f:
    json.dump(games, f, indent=4)