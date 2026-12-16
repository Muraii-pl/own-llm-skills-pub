# mg-plugins

Marketplace z pluginami dla Claude Code, Cursora i Codexa.
Każdy plugin ma jedną wspólną treść i trzy manifesty.

| Plugin | Obszar | Co zawiera |
|---|---|---|
| `angular-best-practices` | frontend | skill: praktyki Angulara dopasowane do wersji i architektury repo |
| `git-guardrails` | general | skill `commit-message`, reguły Cursora, hook blokujący niebezpieczne komendy gita |

```
.
├── .claude-plugin/marketplace.json      # marketplace dla Claude Code
├── .cursor-plugin/marketplace.json      # marketplace dla Cursora
├── .agents/plugins/marketplace.json     # marketplace dla Codexa
└── plugins/
    ├── general/                             # pluginy dla każdego projektu
    │   └── git-guardrails/
    │       ├── .claude-plugin/ .cursor-plugin/ .codex-plugin/   # manifesty
    │       ├── skills/commit-message/SKILL.md     # commity i opisy PR
    │       ├── rules/                             # reguły Cursora (.mdc)
    │       │   ├── git-safety.mdc                 #   alwaysApply: true
    │       │   └── commit-messages.mdc            #   dobierana po opisie
    │       └── hooks/
    │           ├── guard_git.py                   # wspólny skrypt hooka
    │           ├── hooks.json                     # Claude Code: PreToolUse/Bash
    │           └── cursor-hooks.json              # Cursor: beforeShellExecution
    ├── frontend/
    │   └── angular-best-practices/
    │       ├── .claude-plugin/ .cursor-plugin/ .codex-plugin/   # manifesty
    │       └── skills/angular-best-practices/SKILL.md
    └── backend/                             # na razie pusty, zob. README.md
```

## git-guardrails: co blokuje hook

Hook uruchamia się przed każdą komendą powłoki agenta i odrzuca:

- force push (`--force`, `--force-with-lease`, `+refspec`) na `main`, `master`, `develop`,
- `--force` / `-f` na dowolną gałąź (podpowiada `--force-with-lease`),
- `--no-verify` w każdej komendzie gita,
- `git add` plików wyglądających na sekrety (`.env*`, `*.pem`, `*.key`, `id_rsa*`, `credentials.*`),
- `git reset --hard` i `git clean -f`.

Powód blokady trafia do agenta, więc może zaproponować bezpieczną alternatywę.
Skrypt potrzebuje tylko `python3`. Test ręczny:

```bash
echo '{"tool_input":{"command":"git push -f origin main"}}' \
  | python3 plugins/general/git-guardrails/hooks/guard_git.py; echo "exit=$?"
```

Reguły `.mdc` są tylko dla Cursora. W Claude Code ich odpowiednikiem jest
skill i hook; w Codexie plugin dostarcza sam skill.

## Instalacja

### Claude Code
Lokalnie, bez marketplace:
```bash
claude --plugin-dir ./plugins/frontend/angular-best-practices
```
Z marketplace (lokalnego folderu albo repo na GitHubie):
```
/plugin marketplace add ./ścieżka/do/tego/repo      # lub: /plugin marketplace add user/repo
/plugin install angular-best-practices@mg-plugins
/plugin install git-guardrails@mg-plugins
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
Przy wydaniu podbij `version` we wszystkich trzech `plugin.json` danego pluginu.
