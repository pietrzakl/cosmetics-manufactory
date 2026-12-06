---
name: cosmetics-quality
description: Prowadź kontrole przed i po produkcji, wyposażenie, higienę, odchylenia, QC, lessons learned, rozliczenie i zamknięcie dnia bez nieuprawnionego zatwierdzania partii.
---

# Kontrole, jakość i zamknięcie dnia

Przeczytaj AGENTS.md, quality/lifecycle.md, quality/sop/, odpowiednie quality/test-methods/ oraz manufacturing/facilities/kitchen-risk.md. Korzystaj ze skilli cosmetics-inventory i cosmetics-production.

## A. Sprzęt i przygotowanie stanowiska

- Nowy sprzęt: sprawdź istniejące EQ-ID, utwórz/uzupełnij manufacturing/equipment/EQ-NNN.yaml (model, przeznaczenie, parametry potwierdzone, identyfikacja i stan). Środek do sprzątania zapisuj w manufacturing/cleaning/CLN-NNN.yaml, nie w katalogu surowców kosmetycznych. Kontrola przyrządów do manufacturing/calibration/; zapisuj datę, wzorzec/bufor, odczyt, kryterium, rezultat. Kontrola wagi odważnikiem bez certyfikatu nie jest formalnym wzorcowaniem. Stosuj SOP-007.
- Dla każdej produkcji twórz osobne rekordy pre/post w manufacturing/cleaning/, z unikatowym CL-YYYY-MM-DD-NNN, odniesieniem do receptury/partii i procedur. W razie braku formalnej partii odnoś się do working-log. Odczytaj istniejące rekordy przed wyborem ID.
- Przed produkcją: separacja żywności, domowników i zwierząt, stanowisko, dedykowany sprzęt, wentylacja/oświetlenie, mycie, dezynfekcja, faktyczny preparat i wymagany czas kontaktu, suchość, środki ochrony odpowiednie do SDS i procesu, faktyczne użycie, kontrola pomiarów. Oznacz każdy wynik jako potwierdzony lub nieustalony; rozróżniaj zamiar, fotografię opakowania i faktyczne użycie. Nie deklaruj formalnego fit testu maski na podstawie samodzielnej kontroli szczelności.
- Gotowość oceniać warunkowo na podstawie rzeczywistych kontroli i ryzyka; przy poważnej niewiadomej wstrzymaj niebezpieczną czynność. Nie odznaczaj kontroli bez deklaracji/obserwacji.

## B. Kontrola poprodukcyjna

Zapisz osobny rekord z rzeczywistymi czynnościami: usunięcie produktu z obszaru żywności, umycie urządzeń i stanowiska, dezynfekcja, zastosowany środek/czas, suszenie, wizualny wynik, przywrócenie pomieszczenia do użytku. Dla SCI i innych pylących składników stosuj SOP-002: prewencyjne oczyszczenie otoczenia i sąsiednich urządzeń oraz sprawdzenie osadów. „Wszystko przetarte” potwierdza czynność, nie automatycznie wynik kontroli wizualnej. Nie mieszaj chemikaliów; stosuj instrukcje środków i urządzeń.

Zachowuj status PARTIALLY_DOCUMENTED, jeśli istotne pola są niepotwierdzone. Zgłoszenie użytkownika o udostępnieniu kuchni to deklaracja, nie niezależne zwolnienie higieniczne. Powiąż dokument pre/post z logiem partii.

## C. QC i dojrzewanie

1. Odczytaj aktualną recepturę, ryzyka, plan kontroli i odpowiednią metodę. Brak metody: przygotuj protokół testu z warunkami, kryterium i jednostkami przed pomiarem, nie ustalaj arbitralnych kryteriów po wyniku.
2. W zależności od produktu zapisuj m.in. wygląd, masę, deformacje, pęknięcia, twardość, czas suszenia/dojrzewania, musowanie/pianę, osad, śliskość, pH z rozcieńczeniem/temperaturą/metodą, stabilność i — dla produktów wodnych — właściwe wymagania mikrobiologiczne. Dla mydeł CP nie utożsamiaj upływu czasu ani pH z dowodem braku wolnego ługu.
3. Rejestruj faktyczne wyniki z datą i źródłem; gdy wynik nieznany, pozostaw pending. Nie zapisuj QC_PASSED bez wymaganych dowodów i decyzji zgodnych z quality/lifecycle.md oraz schematem. Przy istotnych niewyjaśnionych zagrożeniach utrzymaj wstrzymanie użycia, w formalnym rekordzie odpowiedni status. Brak potwierdzonego limitu aromatu nie zostaje rozwiązany samym suszeniem. HOBBY_ONLY nie oznacza potwierdzenia bezpieczeństwa ani zgody na sprzedaż.
4. Nie awansuj statusu regulacyjnego ani nie deklaruj GMP, CPSR, PIF, CPNP lub gotowości rynkowej. Obecny walidator blokuje statusy komercyjne.

## D. Lessons learned i odchylenia

- Zapisz obserwację w logu: co, kiedy, wartości, skutek, decyzja użytkownika. Hipotezę i rekomendację oznacz oddzielnie. Istotne odchylenie, wymagające osobnego śledzenia, zapisz w quality/deviations/ lub quality/capa/ zgodnie z istniejącymi konwencjami; nie twórz fikcyjnego CAPA dla każdej różnicy 1 g.
- Powtarzalny wniosek przenieś do właściwego draftu procesu lub SOP, wskaż źródło (ID partii), zachowaj status DRAFT i pierwotny plan użyty w partii. Zmiana zatwierdzonej wersji przez PR, zgodnie z zasadami wersjonowania. Nie oznaczaj proponowanej poprawki jako zwalidowanej.
- Przykłady z rzeczywistej partii: pylenie SCI — SOP-002 i kolejne próby procesu; zbyt szybkie dodanie wody różanej — dozowanie małymi porcjami, pomiar zużycia i obserwacja spoistości. Wnioski odczytuj z aktualnego draftu, nie z pamięci rozmów.

## E. Zamknięcie dnia / wznowienie

Gdy użytkownik pyta „co jeszcze na dzisiaj?” lub „automatycznie zaktualizuj co możesz”:
1. Odczytaj otwarty log, pre/post, draft, rozliczenie i ewentualne QC.
2. Zaksięguj rozchody możliwe do uzgodnienia (skill inventory), uzupełnij potwierdzone dane, przenieś uzgodnione wnioski do draft/SOP. Nie księguj drugi raz i nie zakładaj zakończenia fizycznej pracy.
3. Sprawdź spójność: aktualny etap, plan vs wykonanie, braki identyfikacji i jednostek, porządki, sprzęt, otwarte ryzyka, rzeczywiste stany dokumentów. Wskaż niedomknięte czynności fizyczne (np. oznaczenie partii, suszenie, test), rozróżniając od aktualizacji repo.
4. Jeśli właściwe, zaktualizuj ROADMAP tylko na podstawie spełnionych kryteriów; nie odznaczaj pełnej inwentaryzacji lub formalnego wdrożenia, gdy nadal istnieją braki.
5. Podaj krótkie podsumowanie: wykonane, otwarte, najbliższy krok. Na tym etapie nie wymyślaj nowych prac tylko po to, aby rozbudować system.

Repo ma być wystarczające do odtworzenia kontekstu: każdy log zawiera odnośniki do receptury, kontroli, rzeczywistego rozliczenia i statusu. Przy wznowieniu odczytaj je zamiast korzystać z nieaktualnych notatek agenta.
