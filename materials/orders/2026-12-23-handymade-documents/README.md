# HandyMade – dokumentacja oczekiwanego zamówienia

Stan na 2026-12-23: **AWAITING_DELIVERY**. Pobrano 31 publicznych oryginalnych PDF (12 CoA, 7 TDS, 6 IFRA, 6 deklaracji alergenów), w tym dokumenty alternatywnych partii. Nie przypisano żadnego dokumentu do opakowania faktycznie odebranego.

Pełny [indeks dokumentów i źródeł](index.json). Dla każdego PDF zachowano datę wystawienia, źródło, SHA-256, rozmiar, liczbę stron oraz numer partii (jeśli dokument jest partiowy).

| SKU | Partia widoczna w ofercie | Termin w ofercie | PDF (wszystkie partie) |
|---|---|---|---:|
| OL006_100 | BB20261101 | 2028-03 | 3 |
| ALK005_500 | M250551N | 2027-05 | 2 |
| VO238_10 | 20260115SF | 2028-01 | 10 |
| SOL010_1 | 12032026SZMM | 2031-12 | 2 |
| VO279_10 | 260511MSM | 2028-10 | 5 |
| KON111_100 | EVI0002840 | 2029-01 | 3 |
| VO344_10 | 2047408195 | 2028-06 | 6 |

## Przy odbiorze

- Odczytać fizyczne etykiety, ilości, terminy i numery partii.
- Dopasować CoA oraz (dla zapachów) IFRA i deklarację alergenów do faktycznego numeru partii; jeśli nie pasuje, uzyskać właściwe dokumenty.
- Pobrać karty charakterystyki (SDS/KCh) z konta HandyMade dla zakupionych produktów. Witryna wskazuje konieczność logowania; nie pobrano SDS.
- Fakt przyjęcia, identyfikatory RM i loty utworzyć dopiero po weryfikacji dostawy. Nie zwiększać stanu magazynowego teraz.
- Dokumenty nie są oceną bezpieczeństwa ani zgodą na sprzedaż. HOBBY_ONLY.
