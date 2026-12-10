# Zasady pracy: ARC-DERA-HRI

## Submission-first editorial directive (2026-11-07)

Follow [RESEARCH.md](RESEARCH.md#submission-first-publication-policy-author-directive-2026-11-07): prioritize author-approved submission of a scientifically defensible, completed manuscript over indefinite polishing driven by fear of rejection. An achievable publication even at 20 verified Polish evaluation points is preferable to an unpublished manuscript, but points and acceptance are not guaranteed. Prepare a journal shortlist, requirements, submission package and author decision; after rejection, propose revision and resubmission. Never bypass evidence, ethics, consent, novelty, safety or author-approval gates; do not submit, contact publishers or incur APC without explicit author approval.


## Przed zmianą
- Przeczytaj `README.md`, odpowiednie strony `docs/`, `CHANGELOG.md`, otwarte Issues i PR-y.
- **KISS:** jeden cel zmiany, minimalna liczba plików, brak frameworków, modułów i zależności „na zapas”.
- Publiczna witryna jest w `site/`, dokumentacja wewnętrzna w `docs/`. Architektura, bezpieczeństwo i ADR mają osobne kontrakty; nie publikuj tych źródeł automatycznie.

## Rygor naukowy
- Rozdzielaj: treść źródła → hipotezę → zatwierdzoną decyzję → badanie → wynik.
- Nie nazywaj skali zwalidowaną, nie zakładaj liczby czynników ani skoringu przed empirycznym uzasadnieniem.
- Kanoniczne banki `instruments/*.csv` mają **niezmienne ID i brzmienia**. Każda korekta pytania to nowa wersja; nie przepisuj historii.
- Nie myl samoopisu z pomiarem fizjologicznym ani korelacji z przyczynowością. Rozdzielaj brak kanału od braku odpowiedzi.
- Nowy dokument źródłowy: zaktualizuj istniejącą właściwą stronę i `site/sources.md`; nowy plik tylko dla odrębnego celu.

## Kod, testy i dokumentacja
- Python standard library, PEP 8, proste funkcje i tylko wymagane zależności. Bez zbędnej abstrakcji i pustych atrap.
- Utrzymuj podstawowe testy integralności instrumentu; nie maskuj usterek usuwaniem testów.
- Po zmianach dokumentacji zweryfikuj linki i uruchom `python -m mkdocs build --strict`, o ile MkDocs jest dostępny; w innym razie jasno odnotuj brak testu i sprawdź workflow.
- `README.md` = zwięzły punkt wejścia; `site/` = zatwierdzone materiały publiczne; `docs/` = dokumentacja wewnętrzna; `CHANGELOG.md` = historia; `instruments/` = pełne brzmienia pozycji. Nie dubluj tych treści.
- Żadnych płatnych usług, własnego API, danych osobowych ani nagrań w publicznym repozytorium.

## Zamykanie pracy
- Dla zmian wymagających przeglądu preferuj PR; po scaleniu **usuń gałąź**, zamknij lub uaktualnij Issue, nie zostawiaj martwych PR-ów.
- Małe, atomowe aktualizacje samej dokumentacji mogą trafiać bezpośrednio na `main`, jeśli zapobiega to tworzeniu zbędnych gałęzi.
- Podaj pliki, zakres, wynik rzeczywistych testów, status publikacji Pages i nierozstrzygnięte blokery. Nie ogłaszaj sukcesu publikacji bez potwierdzenia działania strony.

## Cykl autonomiczny i kryteria ukończenia
- Przy wyborze JUMP, rezerwacji pracy, użyciu skilli, testach exact-SHA, przeglądzie i sprzątaniu czytaj [procedurę agentów](docs/development/agent-workflow.md).
- Obowiązujące zasady metodologiczne, brak zwalidowanego instrumentu, niezmienne identyfikatory pozycji i zakaz nieuprawnionych badań pozostają nadrzędne wobec ogólnych wzorców.
- Przed integracją sprawdź aktualne Issues, wymagane CI/review i osobno publikację MkDocs. Nie traktuj `COMMENT` jako formalnego zatwierdzenia GitHub.

## Ochrona publikacji i przeglądy

`site/` jest jedynym źródłem GitHub Pages. Każdy plik wymaga wpisu w `config/pages-policy.json` i walidacji `python scripts/validate_pages.py`. Nie publikuj instrukcji dla agentów, promptów, notatek redakcyjnych i porad współtworzenia repozytorium. Dla prywatnych repozytoriów osobno zweryfikuj widoczność strony. Nie publikuj automatycznie po merge; publikację zatwierdza właściciel.

**DoR:** cel, SHA, zakres, ryzyko R0–R3, wpływ na kwestionariusz, podstawy merytoryczne i kryteria testów. **DoD:** rzeczywiste wyniki testów na HEAD SHA, aktualne źródła, niezależny review i uprawniony merge. R0 oznacza redakcję, R1 drobną poprawkę bez zmiany instrumentu, R2 zmianę kodu, kontraktu lub polityki, R3 publikację, badanie z udziałem ludzi lub dane wrażliwe. Sam CI nie poświadcza walidacji psychometrycznej ani zgody etycznej.

Wynik kompilacji witryny trafia wyłącznie do ignorowanego `build/site/`, oddzielnie od źródła `site/`. Zachowuj tylko funkcjonalne katalogi, a wyniki, metody i dane przechowuj przy właściwym badaniu. Nie zmieniaj reguł publikacji ani poufności.

## Runbook (obowiązkowy)
Utrzymuj [runbook](docs/runbook.md) jako kanoniczną instrukcję operacyjną. Aktualizuj go w tym samym PR co zmiana poleceń, środowiska lub procedur awaryjnych; nie usuwaj ani nie duplikuj.

## Decyzja właściciela naukowego: wkład przyrostowy (2026-12-10)

Dla wszystkich istniejących i przyszłych artykułów bezwzględną nowość zastępuje ocena wartości naukowej. Dopuszczalne są przyrost wiedzy, rozszerzenie lub porównanie metod, replikacja bezpośrednia lub konceptualna, walidacja, analiza ograniczeń oraz zastosowanie istniejącego rozwiązania w innym kontekście. Częściowa zbieżność z literaturą sama w sobie nie uzasadnia BLOCKED, HOLD ani NO-GO. Dokumentuj podobieństwa, cytowania, cel poznawczy, adekwatną metodę i proporcjonalne twierdzenia. Zachowaj zasady odrębności publikacji i unikaj podwójnego publikowania tych samych wyników. Ponownie oceń wcześniejsze blokady wynikające wyłącznie z niedostatecznej nowości i kontynuuj pierwsze dopuszczalne zadanie po zapisaniu uzasadnienia. Niniejsza decyzja zastępuje wcześniejsze wymagania bezwzględnej nowości w lokalnych planach i bramkach; pozostałe wymogi metodologiczne, etyczne, bezpieczeństwa, uprawnień, CI i publikacji zachowują moc. Decyzja nie potwierdza wyników ani nie zastępuje zgody na pomiary, integrację lub publikację.
