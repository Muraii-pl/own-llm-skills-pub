---
name: commit-message
description: >-
  Pisze komunikaty commitów i opisy pull requestów zgodne z konwencją repo
  (domyślnie Conventional Commits). Używaj, gdy użytkownik prosi o commit,
  "zacommituj", "opisz zmiany", "przygotuj PR/MR" albo gdy trzeba podsumować
  diff przed wypchnięciem.
---

# Commity i opisy PR

## Najpierw konwencja repo

1. Przejrzyj `git log --oneline -20`. Jeśli repo ma własny styl (prefiks
   ticketu `ABC-123:`, język, wielkość liter), trzymaj się go.
2. Sprawdź `CONTRIBUTING.md`, `commitlint.config.*`, `.gitmessage`
   i instrukcje agenta (AGENTS.md, CLAUDE.md, rules).
3. Dopiero gdy nic z tego nie istnieje, użyj Conventional Commits.

## Zanim zacommitujesz

- Przeczytaj `git status` i `git diff --staged`. Opisuj to, co faktycznie
  jest w stage'u, a nie to, co miało być zrobione.
- Nie dodawaj plików z sekretami (`.env`, klucze, `credentials.*`).
- Jeden commit = jedna logiczna zmiana. Gdy diff miesza refaktor z nową
  funkcją, zaproponuj podział.
- Nie używaj `--no-verify`. Gdy hook pre-commit nie przechodzi, napraw
  przyczynę.

## Format commita (Conventional Commits)

```
<typ>(<zakres>): <co się zmienia, tryb rozkazujący, ≤ 72 znaki>

<dlaczego: kontekst i motywacja, zawijane na 72 znakach>

<stopka: Refs: ABC-123, BREAKING CHANGE: ...>
```

Typy: `feat`, `fix`, `refactor`, `perf`, `test`, `docs`, `build`, `ci`,
`chore`. Zakres to moduł lub obszar (`auth`, `api`, `ui`), opcjonalny.

Zasady:
- Tytuł mówi *co*, treść mówi *dlaczego*. "Jak" widać w diffie.
- Bez kropki na końcu tytułu i bez ogólników ("poprawki", "update").
- Zmianę łamiącą kompatybilność oznacz `!` po typie i stopką
  `BREAKING CHANGE:`.

Przykład:

```
fix(auth): odświeżaj token przed wygaśnięciem sesji

Token wygasał w trakcie długich formularzy i użytkownik tracił dane.
Odświeżamy go 60 s przed końcem ważności.

Refs: WEB-412
```

## Opis PR / MR

```
## Co
Krótko: jaka zmiana i w którym obszarze.

## Dlaczego
Problem albo wymaganie, link do ticketu.

## Jak przetestować
Kroki do odtworzenia, komendy, konto testowe.

## Ryzyka
Migracje, flagi, wpływ na inne moduły. "Brak", jeśli nie ma.
```

Tytuł PR = tytuł głównego commita. Nie wklejaj całego diffu.
