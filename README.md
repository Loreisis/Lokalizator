# Lokalizator sprzętu

Wewnętrzna testowa aplikacja webowa do lokalizowania sprzętu i przenoszenia go
między salami. Umożliwia szybkie sprawdzenie, gdzie znajduje się dany
sprzęt, oraz zapisuje historię przeniesień (kto, kiedy, skąd, dokąd).

## Funkcje

- Logowanie użytkowników (hasła hashowane, długotrwałe sesje)
- Przeglądanie sal i sprzętu w nich się znajdującego
- Wyszukiwarka sprzętu z podpowiedziami
- Przenoszenie sprzętu między salami bez przeładowania strony (AJAX)
- Historia przeniesień z informacją o wykonującym
- Panel administratora (użytkownicy, sale, sprzęt)
- Grupy kolorystyczne sal
- Tryb ciemny, interfejs responsywny (Bootstrap 5.3)
- PWA — możliwość dodania do ekranu głównego telefonu

## Stack

- **Backend:** Python 3.10+, Flask
- **Baza:** SQLite (plik `eq.db`, tworzony automatycznie)
- **Autoryzacja:** Flask-Login, hasła hashowane przez Werkzeug
- **CSRF:** Flask-WTF
- **Frontend:** Bootstrap 5.3, Jinja2, JavaScript

## Wymagania

- Python 3.10+
- pip

## Struktura projektu

```
Lokalizator/
├── app.py                  # główna aplikacja Flask, trasy
├── database.py             # warstwa dostępu do bazy
├── schema.sql              # schemat bazy
├── create_admin.py         # skrypt tworzenia pierwszego admina
├── room_groups.py          # przypisanie sal do grup kolorystycznych
├── apply_room_groups.py    # skrypt synchronizujący grupy z bazą
├── requirements.txt        # potrzebne biblioteki
├── templates/              # szablony Jinja2
└── static/                 # pliki statyczne (CSS, ikony, manifest PWA)
```

## Konfiguracja produkcyjna

### Klucz sesji (SECRET_KEY)

Aplikacja używa zmiennej środowiskowej `SECRET_KEY` do podpisywania
ciasteczek sesji. W kodzie jest tylko placeholder deweloperski —
**na produkcji trzeba ustawić prawdziwy, losowy klucz.**

Należy wygenerować go raz na serwerze:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

Ustawić jako stałą zmienną środowiskową systemu (przez systemd, Docker
albo konfigurację serwera). **Nie należy commitować prawdziwego klucza
do repozytorium.**

### Baza danych

Baza to plik `eq.db` (SQLite). Nie jest przechowywana w repozytorium,
trzeba ją dostarczyć osobno na serwer.

Przy pierwszym uruchomieniu aplikacji, jeśli `eq.db` nie istnieje,
zostanie utworzony pusty plik bazy. Aby utworzyć pierwsze konto
administratora:

```bash
python create_admin.py
```

### Uruchomienie produkcyjne

Wbudowany serwer Flaska (`python app.py`) **nie nadaje się do produkcji**.
Należy użyć rozwiązania dopasowanego do architektury serwera.



## Uwagi dla administratora

- Hasła hashowane PBKDF2 (Werkzeug, domyślne parametry).
- SQLite z trybem WAL — bezpieczne dla kilku równoczesnych użytkowników,
  nie skaluje się do setek. Przy skali 10 użytkowników w zupełności
  wystarczająca.

## Uruchomienie lokalne (dla developera)

```bash
python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # Linux / macOS

pip install -r requirements.txt
python create_admin.py   # w przypadku braku dostarczonej z zewnątrz bazy danych z już gotowym kontem admina 
python app.py
```

Aplikacja domyślnie stoi na linku: `http://localhost:5000`
Należy to zmienić prze wprowadzeniem na produkcję.


## Licencja

Aplikacja wewnętrzna — nieprzeznaczona do publicznej dystrybucji.
