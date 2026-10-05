"""
Konfiguracja przypisania sal do grup kolorystycznych.

Każda sala ma przypisaną grupę, która decyduje o kolorze jej kafelka
na stronie głównej oraz kolorze nagłówka w widoku sali. Gradienty
dla poszczególnych grup są zdefiniowane w static/style.css
(klasy .bg-grad-<grupa>).

Dostępne grupy:
    deb       — niebieski
    sww       — czerwony
    snw       — żółty
    magazyn   — fioletowy
    inne      — szary (domyślna, gdy sala nie jest wymieniona poniżej)

Jak dodać lub zmienić przypisanie:
    1. Wpisz nazwę sali (dokładnie tak, jak w bazie) i grupę w słowniku
       ROOM_GROUPS poniżej.
    2. Uruchom skrypt aktualizujący:

        python apply_room_groups.py

    Skrypt porówna stan bazy z tym plikiem i zaktualizuje kolumnę
    group_name w tabeli rooms.

Uwaga: nazwy sal muszą się zgadzać co do znaku (włącznie z polskimi
znakami i wielkością liter). Jeśli sala jest w bazie, ale nie ma jej
w tym słowniku, przyjmie grupę domyślną „inne”.
"""


# Słownik: nazwa sali (jak w bazie) -> nazwa grupy kolorystycznej.
# Formatowanie wyrównane kolumnami dla czytelności.

ROOM_GROUPS = {
    "Deb 1":           "deb",
    "Deb 2":           "deb",
    "Deb 3":           "deb",
    "Deb 4":           "deb",
    "Deb 5":           "deb",
    "Deb 6":           "deb",
    "Atlantyk":        "deb",
    "Pacyfik":         "deb",
    "Aula":            "deb",
    "BO":              "sww",
    "SOR":             "sww",
    "OIT":             "sww",
    "OITD":            "sww",
    "PuTech 1":        "snw",
    "PuTech 2":        "snw",
    "PuTech 3":        "snw",
    "RKO 1":           "snw",
    "RKO 2":           "snw",
    "OSCE 1":          "snw",
    "OSCE 2/3":        "snw",
    "PSP":             "snw",
    "PuChir":          "snw",
    "PuPoł":           "snw",
    "PuPor":           "snw",
    "VR":              "snw",
    "Magazyn główny":  "magazyn",
    "Magazyn PuTech":  "magazyn",
    "Magazyn PuPiel":  "magazyn",
    "Magazyn PuChir":  "magazyn",
    "Wypożyczone":     "inne",
    "Nieprzypisane":   "inne",
    "Poddasze":        "inne"


}