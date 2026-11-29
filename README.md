# ARC-DERA-HRI

**Dynamic Embodied Relational Affect in Human–Robot Interaction**

Rozwój i walidacja kwestionariusza samoopisowego doświadczeń afektywnych po konkretnej interakcji człowieka z robotem. **Status: wersja rozwojowa v3.0; brak danych potwierdzających trafność, rzetelność i strukturę czynnikową.**

Aktualny model proponuje **pięć domen i 45 pozycji głównych**: EAR-D (11), SEI-D (12), SAP-D (10), MP-D (4), RAR-D (8). Dodatkowe pozycje M1–M3 opisują strategie regulacji, a F1 przekonanie o możliwym przyszłym wpływie interakcji. **Łącznie 49 pozycji.** Treść pozycji, skoring i interpretacja wyników nie są jeszcze zatwierdzone psychometrycznie.

## Dokumentacja

- [Strona projektu](site/index.md) i [model](site/model.md)
- [Kwestionariusz i administracja](site/instrument.md) · [**polski formularz Word (DOCX)**](instruments/dera_hri_v3_pl.docx) · [wersja do czytania w MkDocs](site/questionnaire-pl.md)
- [Protokół trafności treściowej](site/content-validity.md), [kompletny arkusz ekspercki v3](instruments/dera_hri_v3_expert_form.csv), [ocena pokrycia pięciu domen](instruments/dera_hri_v3_domain_review.csv), [analiza CVR/CVI](tools/content_validity.py) i [wywiady poznawcze](site/cognitive-interviews.md) i [plan walidacji](site/validation.md)
- [Źródła i wersje](site/sources.md), [historia zmian](CHANGELOG.md)
- Banki: [v3.0-PL (tłumaczenie robocze)](instruments/dera_hri_v3_pl.csv), [v3 (EN)](instruments/dera_hri_v3.csv), [v2.1 (PL)](instruments/dera_hri_v2_1.csv), [v2 (PL)](instruments/dera_hri_v2.csv)

Dokumentacja MkDocs: **https://matpomgit.github.io/arc-dera-hri/** (poprzednia publikacja GitHub Actions zakończona sukcesem).

## MkDocs

```bash
python -m pip install -r requirements-docs.txt
python -m mkdocs serve
python -m mkdocs build --strict
```

Workflow [publikacji Pages](.github/workflows/pages.yml) uruchamia testy, buduje MkDocs i wdraża dokumentację z `main`.

Prace zgodnie z [KISS i zasadami agentów](AGENTS.md). Narzędzie dotyczy pomiaru HRI; odrębne eksperymenty z humanoidami należą do ARC-SAPIENS. Otwarte decyzje metodologiczne: [Issue #1](https://github.com/MatPomGit/arc-dera-hri/issues/1).
