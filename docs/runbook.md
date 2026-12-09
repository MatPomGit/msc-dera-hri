# Runbook msc-dera-hri

## Przygotowanie
Sprawdź `git rev-parse HEAD`, `git status --short`, [AGENTS.md](../AGENTS.md), uprawnienia, protokół i dostępne zasoby. Używaj izolowanego środowiska; wersje zależności zgodnie z [CI](../.github/workflows/pages.yml). Nie uruchamiaj niezaufanych PR na stałym runnerze.

## Weryfikacja i odtwarzanie
```bash
python -m pip install -r requirements-docs.txt
python -m unittest discover -s tests -v
python scripts/validate_documentation.py
python scripts/validate_pages.py
python -m mkdocs build --strict
python scripts/validate_pages.py --built build/site
```

Zweryfikuj wersję kwestionariusza, zakres zgód i kompletność pozycji. Testy techniczne i build nie stanowią dowodu trafności psychometrycznej. Nie publikuj danych uczestników ani witryny bez zgody.

Sprawdź strukturę prywatnych formularzy przed agregacją, bez generowania wyników:

```bash
python tools/content_validity.py --validate-only data/E*.csv
```

Aby sprawdzić sam program bez danych, podaj pusty wzorzec
`instruments/dera_hri_v3_expert_form.csv`. Kod wyjścia 0 potwierdza strukturę,
a nie kompletność ocen. Kod 2 wskazuje problem z plikiem. Przekaż jeden plik na
eksperta. Program wykrywa powtórzenie tego samego pliku, ale nie odrębne kopie.

## Diagnostyka i zatrzymanie
Przy FAIL zapisz pierwszy błąd, dokładny SHA, polecenie i wersje narzędzi. Napraw przyczynę i powtórz właściwy test. Zatrzymuj tylko własne procesy, zachowaj wyniki częściowe. Brak danych lub środowiska oznacz NOT_RUN/UNAVAILABLE.

## Odtworzenie i odbiór
Zabezpiecz konfiguracje i wyniki w uprawnionym magazynie; odtwórz poprzedni zweryfikowany SHA w osobnym katalogu i ponownie uruchom kontrole. Nie wykonuj force-push ani automatycznego usuwania danych. W PR zapisz wyniki PASS/FAIL/NOT_RUN oraz blokady. Publikacja i zmiany produkcyjne wymagają odrębnej zgody.
