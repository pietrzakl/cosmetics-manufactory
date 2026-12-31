# Kwalifikacja dostawców — plan roboczy

Status: DRAFT · HOBBY_ONLY · utworzono 2026-12-31. To rejestr dowodów i ramy oceny, nie zatwierdzona procedura GMP, certyfikat, zgoda na sprzedaż ani decyzja o bezpieczeństwie.

## Kryteria i statusy

- UNDER_REVIEW — znane dane wstępne, brak zakończonej kwalifikacji.
- PREFERRED_CANDIDATE — preferencja zakupowa użytkownika poparta udokumentowanymi doświadczeniami; nie kwalifikacja formalna.
- HOLD — ocena lub konkretna partia wymaga wyjaśnienia; nie rozszerzać tego automatycznie na wszystkie towary. Status użycia zawsze wynika z rekordu lot.
- Formalne zatwierdzenie dostawcy nie jest wdrożone w projekcie. Nie nadajemy go na podstawie liczby PDF, deklaracji użytkownika, udanej dostawy ani kontroli technicznej pliku.

| Obszar | Dowód |
|---|---|
| Identyfikacja podmiotu i łańcucha | Sprzedawca, dystrybutor, producent (jeśli znany), wariant i partia |
| Wymagania techniczne | Ustalona specyfikacja dla grup surowców, kryteria akceptacji |
| Dokumentacja partii | CoA z wynikami i limitami, SDS/TDS, IFRA i alergeny według zastosowania, powiązania i daty |
| Historia | Kontrole przyjęcia, zgodność, komunikacja, terminowość, reklamacje, odpowiedzi i działania |
| System jakości | Kwestionariusz, ocena/audyt, zakres dowodów, metody badań, przechowywanie i przepakowywanie, identyfikowalność |
| Weryfikacja niezależna | Plan według ryzyka, wyniki i uzasadnienie częstości — nie oznaczać jako wykonane bez dowodu |

Punkt odniesienia do przyszłej kwalifikacji: ISO 22716:2007, pkt 6.2–6.5 (w szczególności wymagania techniczne, znajomość dostawcy, audyt i uzgodnione metody przy poleganiu na CoA). [Opis normy ISO](https://www.iso.org/standard/36437.html), [GIS — wytwarzanie](https://www.gov.pl/web/gis/wytwarzanie). Przed komercjalizacją uzgodnić procedury i aktualne wymagania z kompetentną osobą. Nie zakładać, że ankieta zastępuje audyt.

## Jak budować historię

1. Przy każdej dostawie dopisz w profilu odnośnik do zamówienia/lotu i osobną datowaną ocenę w assessments/. Zapisz obserwacje użytkownika, dowody i braki oddzielnie. Przy ponownej ocenie tego samego dnia użyj kolejnego sufiksu, nie nadpisuj historii.
2. Dokumenty dotyczące konkretnych surowców przechowuj w materials/documents/ według RM i instrukcji archiwizacji; w documents/README.md kartoteki tylko odnośniki do właściwych oryginałów oraz braki. Dokumenty ogólne dostawcy (np. ankieta, audyt) umieszczaj w documents/ z datą, źródłem i zakresem. Nie twórz zastępczych dokumentów i nie duplikuj PDF.
3. Przy zmianie surowca, partii lub dostawcy sprawdź wariant i identyfikowalność; nie przenoś wyniku z innej partii. Brak lub rozbieżność rejestruj, a po rozwiązaniu dodaj datowaną odpowiedź wraz z dowodem. Nie kasuj wcześniejszej oceny. Nie utożsamiaj subiektywnej oceny z badaniem bezpieczeństwa.
4. Do czasu formalnej kwalifikacji stosuj wyłącznie statusy robocze i HOBBY_ONLY. Nie zmieniaj statusu lotu na podstawie samego profilu dostawcy.

[Szablon oceny](../../templates/supplier-assessment.md). [Rejestr dostawców](README.md).
