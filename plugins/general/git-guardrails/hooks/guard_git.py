#!/usr/bin/env python3
"""Blokuje niebezpieczne komendy gita, zanim agent je uruchomi.

Działa jako:
- hook PreToolUse (matcher: Bash) w Claude Code: wejście ma `tool_input.command`,
  blokada = exit code 2 + powód na stderr;
- hook beforeShellExecution w Cursorze: wejście ma `command`,
  blokada = JSON z `permission: "deny"` na stdout.
"""
import json
import re
import shlex
import sys

PROTECTED_BRANCHES = {"main", "master", "develop"}
SECRET_PATTERNS = [
    r"(^|/)\.env(\..+)?$",
    r"\.pem$",
    r"\.key$",
    r"(^|/)id_(rsa|ed25519|ecdsa)",
    r"(^|/)credentials(\.[a-z]+)?$",
]


def split_commands(cmd: str):
    """Dzieli linię powłoki na pojedyncze komendy (&&, ||, ;, |)."""
    for part in re.split(r"&&|\|\||;|\|", cmd):
        try:
            tokens = shlex.split(part)
        except ValueError:
            tokens = part.split()
        if tokens:
            yield tokens


def git_args(tokens):
    """Zwraca argumenty po `git` (pomija `git -C dir` itp.), albo None."""
    if "git" not in tokens:
        return None
    args = tokens[tokens.index("git") + 1:]
    while args and args[0].startswith("-"):
        args = args[2:] if args[0] in ("-C", "-c") else args[1:]
    return args


def check(tokens):
    args = git_args(tokens)
    if not args:
        return None
    sub, rest = args[0], args[1:]

    if "--no-verify" in rest:
        return "`--no-verify` omija hooki repo. Napraw przyczynę błędu hooka."

    if sub == "push":
        force = any(a in ("-f", "--force") or a.startswith("--force") for a in rest)
        targets = {a.split(":")[-1].lstrip("+") for a in rest if not a.startswith("-")}
        plus_refspec = any(a.startswith("+") for a in rest if not a.startswith("-"))
        if (force or plus_refspec) and targets & PROTECTED_BRANCHES:
            return "Force push na gałąź chronioną ({}) jest zablokowany.".format(
                ", ".join(sorted(targets & PROTECTED_BRANCHES)))
        if any(a in ("-f", "--force") for a in rest):
            return "Użyj `--force-with-lease` zamiast `--force`, i tylko za zgodą użytkownika."

    if sub == "add":
        for path in rest:
            if any(re.search(p, path) for p in SECRET_PATTERNS):
                return "Plik `{}` wygląda na sekret. Nie dodawaj go do repo.".format(path)

    if sub == "reset" and "--hard" in rest:
        return "`git reset --hard` kasuje niezacommitowane zmiany. Zapytaj użytkownika."

    if sub == "clean" and any(a.startswith("-") and "f" in a for a in rest):
        return "`git clean -f` usuwa nieśledzone pliki. Zapytaj użytkownika."

    return None


def main():
    try:
        data = json.load(sys.stdin)
    except json.JSONDecodeError:
        return 0
    command = (data.get("tool_input") or {}).get("command") or data.get("command") or ""

    for tokens in split_commands(command):
        reason = check(tokens)
        if reason:
            msg = "git-guardrails: " + reason
            # Cursor czyta decyzję ze stdout, Claude Code z exit code 2 i stderr.
            print(json.dumps({"permission": "deny", "userMessage": msg, "agentMessage": msg}))
            print(msg, file=sys.stderr)
            return 2

    if "tool_input" not in data:
        print(json.dumps({"permission": "allow"}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
