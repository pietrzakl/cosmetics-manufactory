---
name: cosmetics-inventory
description: Inwentaryzuj i identyfikuj surowce kosmetyczne, zapisuj zakupy, partie, stany i rozchody, pozyskuj i archiwizuj SDS, IFRA, CoA oraz inne dokumenty dostawców.
---

# Inwentaryzacja i dokumentacja surowców

Przeczytaj AGENTS.md i CONTRIBUTING.md. Korzystaj z istniejących rekordów materials/catalog/, materials/lots/, materials/documents/, materials/specifications/ i materials/suppliers/. Wzorce: templates/material.yaml i templates/lot.yaml.

## A. Nowy surowiec lub zakup

1. Odczytaj etykietę, zdjęcie, deklarację i publiczny opis produktu. Zidentyfikuj INCI, nazwę handlową, wariant, dostawcę, producenta, CAS/WE, stężenie, właściwości, warunki przechowywania i zagrożenia tylko tam, gdzie źródło je potwierdza. Dla nieczytelnej etykiety zachowaj null, nie rekonstruuj z domysłów. Nazwa handlowa nie dowodzi składu ani tożsamości partii.
2. Sprawdź katalog pod kątem istniejącego surowca i wariantu. Dopiero gdy jest nowy, wybierz nieużyty RM-NNNN. Zapisz materials/catalog/RM-NNNN.yaml. Dane ogólne surowca oddziel od dostawy. Przykład struktury: RM-0036.yaml.
3. Utwórz osobny wpis materials/lots/ dla rzeczywistego opakowania/dostawy. Zachowaj oryginalny supplier_lot, datę zakupu, odbioru, otwarcia, ważności, nominalną ilość, aktualną ilość i jednostkę, dokładność, źródło. Dla historycznych zapasów o niepełnej identyfikowalności stosuj istniejący wzorzec RM-NNNN-LEGACY-NNN, record_origin: LEGACY. Samo posiadanie SDS i dowodu zakupu nie odtwarza brakującego lotu. Nie zmieniaj historycznego ID ani nie twórz fikcyjnej partii producenta.
4. Dwie paczki o tym samym lot można ewidencjonować oddzielnie. Nie przypisuj rozchodu do konkretnego opakowania bez podstaw. Przy zapisie zbiorczym oznacz niepewność.
5. „100%” to deklaracja zawartości, nie pomiar. Gdy znana pojemność/massa nominalna, oblicz oszacowanie, quantity_accuracy: ESTIMATED. Gdy nieznana, zapisz procent i null dla ilości. Ilość kupiona nie oznacza ilości pozostającej. Utrzymuj precision daty, np. miesiąc; nie myl PAO z terminem producenta. Nie utożsamiaj daty zakupu z datą otwarcia.
6. Zapisz publiczny link do oferty, numer oferty i datę zakupu, jeśli podane. Nie zapisuj prywatnego linku do zamówienia z identyfikatorem użytkownika.

## B. Dokumentacja dostawcy

1. Szukaj dokumentacji konkretnego wariantu u producenta/dostawcy. Odczytaj SDS, IFRA (jeśli dotyczy), CoA, deklaracje alergenów i specyfikacje/TDS. Nie podstawiaj dokumentu innego gatunku, stężenia lub odmiany. Zapisz wersję/daty, źródła i ograniczenia, właściwe klasy zastosowania IFRA, bez przenoszenia wyjątków na inne produkty. Certyfikat stary lub niepowiązany z partią pozostaje dowodem częściowym.
2. W katalogu stosuj pola obsługiwane przez scripts/archive_supplier_documents.py:

| URL | Pole deklarowanej daty |
|---|---|
| sds_url | sds_date |
| ifra_url | ifra_document_date |
| coa_url | coa_date |
| allergen_declaration_url | allergen_declaration_date |
| tds_url | tds_date |
| specification_url | specification_date |

Używaj zweryfikowanych publicznych HTTPS URL bez sekretów; dla brakującego dokumentu null. Nie dodawaj linków do niezaufanych hostów ani prywatnych usług. Nie wymyślaj URL.

3. Workflow .github/workflows/archive-supplier-documents.yml uruchamia się po push odpowiednich zmian do main; dostępny jest również workflow_dispatch (pełny refresh) oraz cotygodniowy refresh w poniedziałek o 04:17 UTC. Push pomija pobranie dokumentu, jeśli istnieje zweryfikowany PDF z identycznym URL i deklarowaną datą. Zmiana URL lub daty wymaga pobrania; połączenia przejściowo niedostępne ponawiane są maksymalnie trzy razy (odstępy 2 i 4 s). Błąd sieci podczas refreshu istniejącego, zweryfikowanego dokumentu oznacza ostrzeżenie, a brak bieżącego dokumentu, błąd integralności lub niepoprawny PDF oznacza FAILURE. SUCCESS z ostrzeżeniem nie potwierdza świeżości dokumentacji. Nie dodawaj dodatkowego pipeline'u bez potrzeby. Obecny skrypt zapisuje oryginalny PDF i metadane JSON w materials/documents/RM-NNNN/<typ>/, używa SHA-256 w nazwie, nie nadpisuje starszych wersji. Format sprawdza technicznie, nie merytorycznie. Maks. 20 MiB. Metadane nowej deklarowanej daty są zachowywane oddzielnie nawet przy identycznym PDF. Testy offline: `python -m unittest discover -s scripts -p 'test_archive_supplier_documents.py'`.
4. Po zapisie katalogu sprawdź run dla commita, potem rzeczywistą obecność PDF i JSON na main. Odczytaj metadane (źródło, data pobrania, hash, rozmiar, declared date, supplier_lot). Nie nazywaj dokumentu zarchiwizowanym tylko dlatego, że istnieje URL lub workflow wystartował. Jeśli pobranie się nie uda, zachowaj link i brak, wskaż wynik run; nie twórz zastępczego PDF udającego oryginał. Jeśli run nadal trwa, podaj jego link i status, bez obietnicy późniejszej pracy. Pipeline nie potwierdza aktualności prawnej ani powiązania z partią.
5. Nie nadpisuj archiwalnych plików ani nie usuwaj dowodów. Przy nowej wersji zachowaj stare metadane i określ, która wersja była dostępna podczas danej produkcji. CoA musi być powiązany z partią, jeżeli jest partiowy.

## C. Rozchód podczas i po produkcji

- Podczas ważenia zapisuj faktyczne ilości w dzienniku partii (skill cosmetics-production); standardowo rozlicz saldo po zakończeniu formowania lub na polecenie użytkownika. Nie odejmuj planu. Przy korekcie przed rozliczeniem zmień wartość faktyczną z historią.
- Przed księgowaniem odczytaj dziennik i aktualne pliki lot. Sprawdź, czy dana operacja była już zaksięgowana; użyj ID partii i lot jako klucza uzgodnienia, uwzględnij wcześniej zaksięgowane korekty. Przy kilku dozowaniach tego samego lotu sumuj faktyczne zużycie.
- Przy znanej ilości i wiarygodnym przypisaniu wpisu: saldo po = aktualne saldo przed − niezaksięgowana ilość w tej samej jednostce. Zachowaj szacunkowy charakter salda. Jeśli saldo ujemne, jednostki niezgodne lub przypisanie niejednoznaczne — nie wymyślaj salda; udokumentuj wyjątek i uzgodnij. Robocze przypisanie na podstawie mocnej wskazówki oznacz wprost.
- Zapisz w rekordzie lotu ID partii, rozchód, saldo przed/po i źródło/założenia, a w dzienniku partii tabelę uzgodnienia z rzeczywistym statusem zapisu. Jeśli saldo nieznane, zapisz rozchód w rekordzie (jeśli lot jednoznaczny), pozostaw saldo null. Gdy lot nieustalony, zostaw rozchód w dzienniku jako nierozliczony. Nie odliczaj od nominalnej masy tylko dlatego, że jest dostępna.
- Korekta po księgowaniu: oblicz różnicę między nowym zużyciem a sumą już zaksięgowanych rozchodów dla tej partii i lotu; zapisz korektę i saldo przed/po, nie odejmuj całej dawki ponownie. Zmiana lotu wymaga odwrócenia rozchodu starego lotu i poprawnego rozliczenia nowego. Jeśli zapis wieloplikowy częściowo się uda, uzgodnij stan przed retry.
- Nie rozliczaj ponownie istniejącej partii tylko dlatego, że wznowiono sesję. Nie zmieniaj dat/lotów na podstawie przypuszczeń.

## D. Rezultat

Podaj ID surowca, ID lotu, aktualne saldo i jego dokładność, link do rekordu, status dokumentacji oraz brakujące dane. Dla rozliczenia podaj sumarycznie przed/zużycie/po i nierozliczone pozycje.

## E. Historia i oceny dostawców

- Po każdym przyjęciu, otrzymaniu dokumentów lub opinii istotnej dla oceny dostawcy uzupełnij [rejestr dostawców](../../../materials/suppliers/README.md), właściwy profil oraz datowaną ocenę w assessments/. Zastosuj [plan roboczy](../../../materials/suppliers/qualification.md) i [szablon](../../../templates/supplier-assessment.md). Jeżeli dostawca nie ma kartoteki, utwórz analogiczną strukturę i dodaj do spisu. Nie zmieniaj historycznej oceny; nowy dowód dopisz w nowym rekordzie lub jawnej korekcie.
- Rozróżnij sprzedawcę, dystrybutora i producenta; cross-linkuj ten sam lot przy różnych rolach. Nie powielaj PDF, stanów, zakupów ani nadaj formalnej kwalifikacji. W documents/README.md aktualizuj odnośniki i braki, źródłowe dokumenty surowców nadal przechowuj według RM. Oceny sensoryczne i zakupowe nie są analizami bezpieczeństwa.
