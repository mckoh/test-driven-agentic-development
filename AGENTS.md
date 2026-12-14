# Anweisungen und Regeln für agentische Entwicklung

* Halte dich bei der Implementierung an die Sprintziele des jeweiligen Sprints. Diese findest du in `docs/*`
* Vermeide Over- und Under-Engineering. Halte dich exakt an die funktionellen Anforderungen im jweiligen Sprint-Dokument in `docs/*`.
* Führe deinen Code in Python (Version 3.12+) aus.
* Erzeuge nur Python-Code - keine zusätzlichen Config-Files. Halte das Repository sauber. Vermeide kompexe Ordnerstrukturen. Füge keine zusätzlichen Python-Dateien.
* Führe nach der Implementierung jeden Sprints die Testcases in `tests/test.py` aus und evaluiere deren Ergebnisse. Korrigiere anschließend Fehler. Nutze beim ausführen der Tests ausschließlich Python/`unittest`
* Füge keine neuen Testfälle ein, außer du wirst vom Nutzer explizit dazu aufgefordert. Falls nicht, nutze ausschließlich die gegebenen Test-Fälle in `tests/`. Wenn du dazu aufgeordert wirst, erstelle Testfälle ausschließlich mit Hilfe von Python/`unittest`. Halte dich beim Formulieren neuer Testfälle an die Vorlage bestehender Testfälle in `tests/`.
* Dokumentiere Code immer als Python-Sphinx-Docstring innerhalb der Funktion/Klasse selbst. Hinterlasse im Code nur kurze Kommentare, um zu erklären, warum etwas auf eine bestimmte Art umgesetzt wird. Achte bei der Kommentar-Dokumentation darauf, keine unnötigen Erklärungen zu hinterlassen, die den Code unnötig aufblähen, obwohl der Code an sich ausreichend spezifisch ist (e.g. "print(test) # Gibt die variable Test als print aus".).
* Ergänze nach der Erfolgreichen Implementierung und Testung neuer Funktionalität einen kurzen "How to use"-Hinweis in README.md. Halte dich bei der Dokumentation in README.md strickt an die Vorgaben von Markdown. Füge keine zusätzlichen Trennlinien ein, sondern strukturiere das Readme lediglich durch Überschriften (#, ##, ### usw.).
