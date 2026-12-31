---
name: cosmetics-production
description: Opracuj recepturę kosmetyku, przygotuj i dokumentuj produkcję krok po kroku, zapisuj rzeczywiste gramatury, urządzenia, parametry, odchylenia i wyniki formowania.
---

# Receptura i prowadzenie produkcji

Przeczytaj AGENTS.md, quality/lifecycle.md, aktualne SOP i szablony. Współpracuj ze skillami cosmetics-inventory i cosmetics-quality.

## A. Receptura / przygotowanie

1. Odczytaj istniejące produkty, receptury, drafty, historię partii i dostępne surowce. Używaj właściwych identyfikatorów RM i jednostek. Nie myl masy bazy z masą pełnej formuły. Dla mydła CP podawaj założenia, ilość tłuszczów i przetłuszczenie; rzeczywistą ilość NaOH zweryfikuj z wiarygodnym kalkulatorem i danymi SAP. Nie akceptuj niezweryfikowanej dawki ługu lub aromatu. Dla produktów wodnych uwzględnij konserwację, pH, stabilność, ryzyko mikrobiologiczne; brak testu nie oznacza trwałości.
2. Nowe propozycje zapisuj w products/<typ>/<produkt>/drafts/ jako DRAFT z product_id i draft_version (SemVer 0.x), z gramaturami, zakresem dodatków, procesem i pending. Zatwierdzoną wersję w recipes/ twórz tylko po spełnieniu wymagań schematu i uzgodnieniu; pełna formuła procentowa musi sumować się do 100% zgodnie z walidatorem. Zachowaj historię i SemVer. Nie nadpisuj użytej wersji ani nie dostosowuj planu po fakcie do rzeczywistego ważenia.
3. Przy rozpoczęciu produkcji znajdź/utwórz ID konkretnego produktu (nie kategorii) i partii bez kolizji; inna baza recepturowa otrzymuje osobne ID zgodnie z CONTRIBUTING.md. Formalny YAML batch wymaga istniejącej wersjonowanej receptury, identyfikatorów surowców i lotów oraz actual_g zgodnych ze schematem. Jeżeli wciąż brak formalnej receptury lub danych, prowadź working-log.md w manufacturing/batches/<produkt>/<rok>/ i wskaż, że to zapis roboczy. Nie obchodź walidatora fikcyjnymi ID, masą ani wersją.
4. Zapisz plan, datę, status HOBBY_ONLY, źródła, odniesienia do receptury, kontroli i sprzętu. Przed produkcją przejdź do kontroli przedprodukcyjnej (skill cosmetics-quality). Nie potwierdzaj gotowości na podstawie samej listy zakupów.

## B. Praca na żywo

- Przy każdym zgłoszeniu faktycznej ilości odczytaj bieżący log, znajdź składnik i wpis magazynowy, zapisz rzeczywiste ważenie obok planu i odchylenie. Dodatkowe surowce zapisz jako poza planem. Wartość kolejnego zgłoszenia dotyczącego tego samego składnika traktuj jako korektę tylko gdy użytkownik tak mówi lub kontekst jest jednoznaczny; nie sumuj automatycznie korekty. Rozróżniaj „dodałem kolejne” od „korekta”.
- Rejestruj jednostkę podaną przez użytkownika, dokładność (np. około 30 ml), źródło, datę i identyfikację lotu. Suma znanych mas to nie całkowita masa wsadu, jeżeli część składników podano w ml lub nieznanej ilości. Oszacowanie całkowitej masy podawaj oddzielnie z założeniem gęstości; nie zastępuj nim pomiaru.
- Dla sprzętu zapisuj EQ-ID i rzeczywiste zastosowanie, osobno nastawę i osiągniętą temperaturę, metodę pomiaru, obroty, czas, o ile zgłoszone. Nie przypisuj odczytu płyty grzewczej do temperatury produktu bez potwierdzenia. Przy „osiągnięta 40” bez metody odnotuj deklarowany odczyt i brak metody.
- Dokumentuj decyzje o akceptacji drobnych odchyleń jako decyzję użytkownika, nie formalne zatwierdzenie. Przy istotnym ryzyku (np. nieznany aromat, ług, zanieczyszczenie, awaria) nie normalizuj błędu; zapisz i wskaż bezpieczny dalszy krok lub potrzebę wstrzymania.
- Po każdej aktualizacji podaj zwięzłe potwierdzenie, running total, odchylenie i następny krok, jeżeli przydatne. Nie przerywaj każdej drobnej operacji powtarzaniem całej listy pytań; zbierz nieblokujące braki na koniec.
- Przy zmianie receptury w trakcie zapisuj faktycznie użyty materiał/ilość oraz przyczynę, zachowując odniesienie do pierwotnej wersji/draftu. Nie zmieniaj historycznego planu.

## C. Zakończenie wytwarzania

Zapisz datę, rzeczywisty etap, liczbę wyrobów (w tym niepełne sztuki, jeśli podane), wymiary, masę, pozostałości i straty tylko gdy znane. Odnotuj warunki suszenia/dojrzewania, lokalizację i etykietę, jeśli potwierdzone. FORMING_COMPLETED może być opisem roboczym w Markdown, ale nie jest formalnym statusem YAML. Nie twórz formalnego rekordu z niedozwolonym statusem.

Zapisz obserwowane zjawiska oddzielnie od hipotez oraz rekomendacji. Następnie:
- skill cosmetics-quality: kontrola poprodukcyjna, otwarte ryzyka, QC, lessons learned;
- skill cosmetics-inventory: rozlicz faktyczne zużycie bez podwójnego księgowania.

Przykład rzeczywistego logu do odczytu: manufacturing/batches/BATH-001/2026/2026-12-06-001-working-log.md. Przykład nie jest domyślną aktywną partią ani wzorem potwierdzenia bezpieczeństwa.
