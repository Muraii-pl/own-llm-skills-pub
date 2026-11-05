# mg-plugins

Marketplace z pluginem **angular-best-practices** dla Claude Code, Cursora i Codexa.
Jeden wspólny `SKILL.md`, trzy manifesty.

```
.
├── .claude-plugin/marketplace.json      # marketplace dla Claude Code
├── .cursor-plugin/marketplace.json      # marketplace dla Cursora
├── .agents/plugins/marketplace.json     # marketplace dla Codexa
└── plugins/angular-best-practices/
    ├── .claude-plugin/plugin.json
    ├── .cursor-plugin/plugin.json
    ├── .codex-plugin/plugin.json
    └── skills/angular-best-practices/SKILL.md   # wspólna treść
```

## Instalacja

### Claude Code
Lokalnie, bez marketplace:
```bash
claude --plugin-dir ./plugins/angular-best-practices
```
Z marketplace (lokalnego folderu albo repo na GitHubie):
```
/plugin marketplace add ./ścieżka/do/tego/repo      # lub: /plugin marketplace add user/repo
/plugin install angular-best-practices@mg-plugins
```

### Cursor
Wrzuć repo na GitHuba i dodaj je jako marketplace w ustawieniach pluginów
(na planach Teams/Enterprise także jako team marketplace).
Publikacja w oficjalnym Cursor Marketplace wymaga zgłoszenia i review: https://cursor.com/marketplace/publish

### Codex
Repo zawiera marketplace w `.agents/plugins/marketplace.json`, więc Codex
uruchomiony w tym repo zobaczy plugin w `/plugins`. Żeby mieć go wszędzie,
dopisz ten wpis do `~/.agents/plugins/marketplace.json` (ścieżkę `path` ustaw
na absolutną albo względną do tego pliku).

## Zmiana wersji
Przy wydaniu podbij `version` we wszystkich trzech `plugin.json`.
