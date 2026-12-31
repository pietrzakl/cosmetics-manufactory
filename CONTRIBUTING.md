# Konwencje
Katalogi kebab-case; identyfikatory SOAP, COND, SHAM, CREAM, BATH, SCRUB + trzy cyfry; RM-0001, EQ-001, FAC-001, SOP-001, TM-001; EXP/DEV/CAPA-YYYY-NNN. Partia PRODUCT-YYYY-NNN. Receptura SemVer: major zmiana zasadnicza, minor zmiana składu/procesu, patch korekta dokumentacji bez zmiany procesu. Nie nadpisuj użytej receptury. Issues planują pracę, pliki przechowują dowody. Jednostki g, °C, min; daty ISO 8601. PR opisuje wpływ na bezpieczeństwo i dokumentację.

## Produkt, wersja, partia i odnośniki

- ID produktu identyfikuje konkretną bazę recepturową lub linię produktu, nie całą kategorię. Istotnie odrębny skład/cel (np. mydło szkolne, kule bez SCI) otrzymuje nowe ID i własny katalog z product.yaml. Iteracje tej samej bazy zachowują ID.
- Szkice mają product_id, draft_version (SemVer 0.x) i datę; zachowuj historyczny plan użyty w partii, a kolejny plan zapisuj jako osobny draft. Formalne, pełne receptury pozostają w recipes/<version>.yaml. Nie utożsamiaj draft_version z zatwierdzonym recipe_version.
- Robocze ID partii: PRODUCT/YYYY-MM-DD-NNN; formalny batch_id zgodny ze schematem. Log wskazuje produkt, konkretny draft i wyjątki od planu.
- W Markdown zapisuj istniejące ID jako względne odnośniki do kanonicznych rekordów (produkt, RM, lot, EQ, SOP, kontrola, partia, odchylenie). Gdy surowiec ma udokumentowane przypisanie lotu, linkuj oba, zachowując status roboczy/niepewność. Nie wyznaczaj lotu na podstawie samego istnienia jednego wpisu; przy braku identyfikacji linkuj katalog lub rejestr nierozdzielonego rozchodu. YAML/JSON zachowują czyste wartości ID oraz ścieżki referencji, nie składnię Markdown.
- Po dodaniu lub przeniesieniu produktu, draftu, lotu lub partii zaktualizuj właściwy indeks oraz wszystkie referencje; sprawdź odnośniki względne. Nie przeliczaj rozchodów podczas korekty klasyfikacji.
