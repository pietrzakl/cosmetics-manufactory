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

## Potwierdzenie dostawcy — 2026-12-29

Zamówienie nr **208893**. Wszystkie 7 partii i terminów są zgodne z [potwierdzeniem dostawcy](supplier-confirmation-2026-12-29.md). Poniżej 20 dokumentów dopasowanych do zapowiedzianych partii (TDS na poziomie produktu); pozostałych 11 PDF dotyczy alternatywnych partii i pozostaje w archiwum. Odbiór i sprawdzenie etykiet nadal oczekiwane.

| SKU | CoA | TDS | IFRA | Alergeny |
|---|---|---|---|---|
| OL006_100 | [PDF](OL006_100/coa/c4d6db1472167bffd73777a53b2f1c4a2a52cf49b7a416c6a611ede3da07faea.pdf) | [PDF](OL006_100/tds/ecd04d31bd1c3519caa4795547b01a184076a7cc7b424d34b9ee523bb2c7dcc4.pdf) | — | — |
| ALK005_500 | [PDF](ALK005_500/coa/9ec20093fda01cb434b2691046f5cdf526af7b05510ab56b3f22e1554fd395e3.pdf) | [PDF](ALK005_500/tds/c0224241bdd16223fe4dd831694d672dd13256e761170e9e3b50e32fffc48678.pdf) | — | — |
| VO238_10 | [PDF](VO238_10/coa/387fa601dd3b2cd611f2bee142eb2ab3f68a92fe09eda09925004545d56cfcf6.pdf) | [PDF](VO238_10/tds/13995b1d06798ef12ca9667d33cfaca35488e4c7576becb12201c54842196ee9.pdf) | [PDF](VO238_10/ifra/db4105414fb96d0bc2a0d0d0a3b81efb3a9fa0ae3657edfeda0b5640767f77ff.pdf) | [PDF](VO238_10/allergens/54dffb8c615650fc473e0ddf6e306368ae7157534141598305fb316951df778a.pdf) |
| SOL010_1 | [PDF](SOL010_1/coa/838fa5d7a7e16e6aa71a3bf5650b09b5447d8c57c2374ac46c361db23fbef318.pdf) | [PDF](SOL010_1/tds/a78d5d9c32b750d420d276936fc876bad34286c1a5c3d3688ac3b91d591d41bd.pdf) | — | — |
| VO279_10 | [PDF](VO279_10/coa/2ea00198f5ac0720afd91ec56042535132b2b5b4d90e51dc75c8bda7aec26a02.pdf) | [PDF](VO279_10/tds/f1141baf16389c8f1511cde79ab31288b72ac6e5e57b3c3d67251a4851e48172.pdf) | [PDF](VO279_10/ifra/210a959438893e020710798036474a650d4720cef5c1ed698d7b3c05643219e2.pdf) | [PDF](VO279_10/allergens/cd978d4f823e55510172181debcf0d849272d725735fa8e061aeeff8ee3e1b5f.pdf) |
| KON111_100 | [PDF](KON111_100/coa/96e8306fec37433f7d66e5a2ff8c68eb5ca3e04d9c29d557434103cb3523b62f.pdf) | [PDF](KON111_100/tds/39b86117a1f3d0031ebfcf7d6ff105f1f9bd6b9328993a06a3e176f338750138.pdf) | — | — |
| VO344_10 | [PDF](VO344_10/coa/b5b73af745cb7116da88030c4b4bdc8b9c78363b9f65982379a99eececf9ceda.pdf) | [PDF](VO344_10/tds/81b4512da1760ca6d284cbb2628b7722515624ee378b9fc78690a1292ac39c8a.pdf) | [PDF](VO344_10/ifra/a2c9e3b5b28e0834376c87d23f5fcf334ec00ca22425125014d4245b2bb3dc00.pdf) | [PDF](VO344_10/allergens/ec5b73951c9b7b11083c173e9df49d71f715b72a88a8970ebc60c6e88bed35b5.pdf) |

## Przy odbiorze

- Odczytać fizyczne etykiety, ilości, terminy i numery partii.
- Dopasować CoA oraz (dla zapachów) IFRA i deklarację alergenów do faktycznego numeru partii; jeśli nie pasuje, uzyskać właściwe dokumenty.
- Pobrać karty charakterystyki (SDS/KCh) z konta HandyMade dla zakupionych produktów. Witryna wskazuje konieczność logowania; nie pobrano SDS.
- Fakt przyjęcia, identyfikatory RM i loty utworzyć dopiero po weryfikacji dostawy. Nie zwiększać stanu magazynowego teraz.
- Dokumenty nie są oceną bezpieczeństwa ani zgodą na sprzedaż. HOBBY_ONLY.
