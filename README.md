# Auktioner

Auktionssajt byggd med Flask och SQLite. Besökare kan söka, filtrera, gilla och
lägga bud. Admin kan skapa, redigera och ta bort auktioner.

## Kom igång

Kopiera först `.env.example` till `.env` och fyll i `SECRET_KEY` (en lång
slumpad text) och `ADMIN_PASSWORD`. Filen `.env` ska aldrig in i git.

Med [uv](https://docs.astral.sh/uv/):

```
uv venv
uv pip install -r requirements.txt
uv run --no-project flask_app.py
```

Eller med vanlig Python (Windows):

```
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python flask_app.py
```

Öppna sedan http://127.0.0.1:5000

Databasen `auction.db` skapas automatiskt från `schema.sql` vid första starten.
Den ligger inte i git. Ta bort filen för att börja om från början.

Exempelauktionerna startas om med nya sluttider, utan bud, när de tar slut.

## Lägga upp på Inleed

Använd en egen underdomän. Länkarna i appen fungerar inte i en undermapp.

1. Skapa appen under **Setup Python App** i DirectAdmin:
   - Python version: `3.9`
   - Application root: `auktioner` (inte i `public_html`)
   - Application URL: underdomänen
   - Application startup file: `passenger_wsgi.py`
   - Application Entry point: `application`
2. Ladda upp filerna till mappen `auktioner`.
3. Skapa `.env` där, utifrån `.env.example`.
4. Lägg till `requirements.txt` under Configuration files och kör **Run Pip Install**.
5. Starta om appen med **Restart**.

## Struktur

```
flask_app.py                  startar appen
passenger_wsgi.py             startfil för webbhotell
security.py                   skydd för formulär och mot för många försök
database.py                   databasanslutning
schema.sql                    tabeller och exempelauktioner
dbrepositories/               SQL-frågor för auktioner och bud
myblueprints/auctions/        alla sidor (routes)
templates/, static/           HTML, CSS och bild
Funktionsbeskrivning.md       detaljerad beskrivning av koden
```
