# Cosmetics Manufactory

Monorepo kosmetyków DIY. Tryb **HOBBY_ONLY** — bez deklaracji GMP i dopuszczenia do sprzedaży.

## Produkcja i receptury

Jeśli szukasz konkretnej wykonanej partii (np. mydła lawendowego), zacznij od **[spisu partii produkcyjnych](manufacturing/batches/README.md)**. Znajdziesz tam bezpośrednie linki do dzienników według rodzaju produktu, daty i nazwy wariantu.

| Produkt | Receptury i szkice | Dzienniki produkcji |
|---|---|---|
| Mydła (CP i inne) | [Mydła](products/soaps/README.md) | [SOAP-001](manufacturing/batches/README.md#mydła-soap-001) · [SOAP-002](manufacturing/batches/README.md#mydła-soap-002) |
| Kule kąpielowe | [Kule kąpielowe](products/bath-bombs/README.md) | [BATH-001](manufacturing/batches/README.md#kule-kąpielowe-bath-001) · [BATH-002](manufacturing/batches/README.md#kule-kąpielowe-bath-002) |
| Odżywki do włosów | [COND-001 — V2 Róża](products/conditioners/rinse-off/README.md) | — |
| Szampony | [Szampony](products/shampoos/) | — |
| Kremy i emulsje | [CREAM-001 — chmurka Kokos](products/creams/cloud/README.md) | — |
| Scruby | [SCRUB-001 — solny Kawa](products/scrubs/dead-sea-salt/README.md) | — |

**Receptura a partia:** szkic w `products/` opisuje plan; dziennik `*-working-log.md` w `manufacturing/batches/` dokumentuje faktyczne naważki, przebieg, odchylenia i obserwacje. Dzienniki odsyłają do powiązanych receptur, kontroli i innych dowodów. Szkic ani dziennik roboczy nie oznaczają formalnego zatwierdzenia.

## Surowce i magazyn

- [Katalog surowców (RM-…)](materials/catalog/) — identyfikacja i właściwości.
- [Partie surowców i dostępność](materials/lots/) — dostawy, loty i rozchody.
- [Dokumenty dostawców](materials/documents/) — SDS, IFRA, CoA i pozostałe dokumenty według identyfikatora surowca.
- [Zamówienia i przyjęcia](materials/orders/).
- [Kartoteki dostawców i historia ocen](materials/suppliers/) i [specyfikacje](materials/specifications/).

## Stanowisko, procedury i jakość

| Szukam | Gdzie |
|---|---|
| Przygotowanie stanowiska i sprzątanie | [Rejestry czyszczenia](manufacturing/cleaning/) |
| Sprzęt i kalibracja | [Sprzęt](manufacturing/equipment/), [kalibracja](manufacturing/calibration/) |
| Pomieszczenia i ryzyka | [Stanowiska](manufacturing/facilities/) |
| Instrukcje wykonywania i kontroli | [Procedury SOP](quality/sop/) |
| Dojrzewanie i kontrola jakości | [SOP dojrzewania](quality/sop/SOP-006-maturation.md), [SOP kontroli jakości](quality/sop/SOP-008-qc.md) |
| Problemy z partią i działania naprawcze | [Odchylenia](quality/deviations/), [CAPA](quality/capa/) |
| Metody badań i stabilność | [Metody badań](quality/test-methods/), [stabilność](quality/stability/) |

## Zarządzanie dokumentacją

- [Roadmapa](ROADMAP.md), [konwencje](CONTRIBUTING.md) i [cykl życia oraz statusy](quality/lifecycle.md).
- [Instrukcje operacyjne dla agentów](AGENTS.md).
- [Szablony rekordów](templates/) — szablony nie są danymi rzeczywistymi.
- Walidacja: `python -m pip install -r scripts/requirements.txt`, następnie `python scripts/validate.py`.

Statusy komercyjne wymagają wdrożenia pełnych bramek. Git nie zastępuje niezależnych kopii zapasowych.
