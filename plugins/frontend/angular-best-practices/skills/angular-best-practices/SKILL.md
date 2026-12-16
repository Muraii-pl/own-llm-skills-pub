---
name: angular-best-practices
description: >-
  Wspiera planowanie, implementację i review kodu Angulara. Dopasowuje
  rozwiązanie do wersji frameworka i lokalnej architektury: komponenty,
  reaktywność, RxJS, formularze, routing, i18n, dostępność, SSR.
  Używaj przy zmianach w aplikacjach lub bibliotekach Angular
  (angular.json, nx.json, importy @angular/core).
---

# Praktyki Angulara

## Najpierw projekt

1. Sprawdź wersje Angulara, TypeScript, RxJS i bibliotek UI
   w manifestach i konfiguracji repo.
2. Odczytaj lokalne standardy wskazane w instrukcjach repo
   i najbliższe poprawne wzorce w kodzie.
3. Stosuj tylko API dostępne w używanej wersji.
   Jeśli nie masz pewności, sprawdź dokumentację tej wersji.
4. Nie zakładaj Signals, standalone, konkretnej biblioteki UI
   ani mechanizmu stanu bez sprawdzenia projektu.
5. Nowsza składnia nie jest powodem do migracji kodu poza zakresem zadania.
6. Przy konflikcie lokalny standard ma pierwszeństwo przed tym skillem.
   Konflikt ujawnij.

## Architektura i reuse

- Wykorzystuj istniejące komponenty (także z bibliotek wspólnych),
  modele, helpery i serwisy.
- Zachowuj granice aplikacji i bibliotek.
- Oddziel prezentację od dostępu do danych zgodnie z architekturą repo.
- Nie twórz nowej abstrakcji dla pojedynczego prostego użycia.
- Zmianę publicznego API współdzielonego komponentu sprawdź we wszystkich
  istotnych miejscach użycia.
- Kod generowany zmieniaj zgodnie z zasadami jego generatora.

## Komponenty i reaktywność

- Standalone / NgModule, Signals / RxJS / store — według wersji i zasad repo.
- Stan pochodny wyliczaj zamiast utrzymywać kopie.
- Nie używaj efektów do synchronizowania stanu pochodnego.
- Uwzględniaj change detection (np. OnPush) przy mutacjach.
- Zarządzaj cyklem życia subskrypcji; unikaj zagnieżdżonych subskrypcji.
- Dobieraj operator współbieżności do zachowania:
  `switchMap`, `concatMap`, `exhaustMap`, `mergeMap` nie są zamienne.
- Nie ukrywaj błędów pustym `catchError` bez uzasadnienia.

## Szablony i listy

- Używaj składni przyjętej w projekcie.
- Zachowuj stabilną tożsamość elementów list (`track` / `trackBy` po id).
  Indeks jako klucz zmiennej listy może powiązać stan widoku
  z niewłaściwym elementem po zmianie kolejności.
- Unikaj kosztownych obliczeń i tworzenia obiektów w szablonie.
- Nie obchodź sanitizacji bez uzasadnionej potrzeby.

## Formularze

- Zachowaj istniejący mechanizm formularzy i typuj wartości.
- Uwzględniaj walidację, błędy serwera, disabled i stan wysyłania.
- Zapobiegaj wielokrotnemu wysłaniu.
- Rozróżniaj wartość pustą i brakującą zgodnie z kontraktem.

## API i modele

- Wykorzystuj istniejące DTO, klienta API i mapowanie.
- Nie twórz konkurencyjnego modelu bez potrzeby.
- Rozróżniaj `null`, `undefined`, pustą wartość i brak uprawnienia.
- Przy braku danych powiązanych zachowuj rekord, chyba że wymagania
  przewidują filtrowanie.
- Kontrola w UI nie zastępuje autoryzacji backendu.
- Nie dodawaj `any`; użyj istniejącego typu albo `unknown` z zawężeniem.

## UI, i18n i dostępność

- Wykorzystuj istniejący design system.
- Zachowaj obsługiwane języki i konwencję kluczy tłumaczeń.
- Dopasuj fallbacki do znaczenia danych.
- Preferuj semantyczne kontrolki; zapewnij etykiety, klawiaturę i focus.
- Sprawdź loading, empty, error i brak uprawnień.

## Routing, zapisany stan i SSR

- Sprawdź konsumentów zmienianych tras i parametrów URL.
- Uwzględniaj zapisane filtry, kolumny i preferencje;
  nie resetuj ich bez analizy kompatybilności.
- Przy SSR uwzględniaj brak API przeglądarki po stronie serwera
  i spójność hydratacji.

## Zakres i weryfikacja

Stosuj politykę weryfikacji z zadania i repozytorium.
Ten skill nie nakazuje tworzenia testów ani uruchamiania lint.
Nie formatuj masowo niezwiązanych plików.
