Movie Library – Python Projekt
Eine einfache, objektorientierte Movie‑Library, mit der Filme verwaltet, gesucht, bewertet, gespeichert und aus Textdateien geladen werden können.
Das Projekt besteht aus zwei Klassen (Movie und Library) sowie einem Hauptskript (main.py), das ein Menü zur Benutzerinteraktion bereitstellt.

📁 Projektstruktur
MovieLibrary/
│
├── Classes/
│   ├── movie.py
│   └── library.py
│
├── textfiles/
│   ├── movies.txt
│   └── mylibrary.txt
│
└── main.py

1. Klasse Movie
Die Klasse Movie repräsentiert einen einzelnen Film.
Beim Erstellen eines Movie‑Objekts werden folgende Attribute gespeichert:
- Titel
- Genre
- Regisseur
- Erscheinungsjahr
- Bewertung (optional)
Beispiel (vereinfacht)
movie = Movie("Inception", "Sci-Fi", "Christopher Nolan", 2010, 9.0)



2. Klasse Library
Die Klasse Library verwaltet alle Filme in einer Liste.
Jedes Element dieser Liste ist ein Objekt der Klasse Movie.
Wichtige Methoden:
✔ addmovie(movie)
Fügt einen Film zur Bibliothek hinzu.
✔ displaymovie()
Zeigt alle Filme an.
Wenn keine Filme vorhanden sind, erscheint eine entsprechende Meldung.
✔ searchmovie(attribute, value)
Sucht Filme anhand eines Attributs, z. B.:
- title
- genre
- director
- year
- rating
Gibt eine Liste der gefundenen Filme zurück.
✔ ratemovie(attribute, value, rating)
Bewertet einen Film mit einer Punktzahl von 0–10 oder setzt die Bewertung auf None.
✔ deletemovie(attribute, value)
Löscht Filme, die dem Suchkriterium entsprechen.
✔ downloadmovies(filename)
Lädt Filme aus einer Textdatei und erstellt Movie‑Objekte.
✔ savemovies(filename)
Speichert alle Filme der Bibliothek in einer Textdatei.

3. Hauptskript main.py
Das Hauptskript steuert die Interaktion mit dem Benutzer.
Es zeigt ein Menü an, über das alle Funktionen der Bibliothek ausgeführt werden können:
Menüoptionen:
- add – Film hinzufügen
- display – Alle Filme anzeigen
- search – Nach einem Film suchen
- rate – Film bewerten
- delete – Film löschen
- save – Filme in Datei speichern
- exit – Programm beenden
Das Programm läuft, bis der Benutzer exit eingibt.
4. Textdateien
movies.txt
Beispieldatei mit Filmen, die geladen werden können.
mylibrary.txt
Datei, in der die aktuelle Bibliothek gespeichert wird.

▶️ Ausführen des Programms
- Projekt herunterladen oder klonen
- In das Projektverzeichnis wechseln
- Programm starten:
python main.py



✔️ Fazit
Dieses Projekt zeigt, wie man mit Python eine einfache, objektorientierte Anwendung zur Filmverwaltung erstellt.
Durch die Trennung in Klassen, die Nutzung von Textdateien und ein interaktives Menü eignet sich das Projekt ideal als Einstieg in:
- Objektorientierte Programmierung
- Dateiverarbeitung
- Benutzerinteraktion über die Konsole
- Strukturierung kleiner Python‑Projekte



