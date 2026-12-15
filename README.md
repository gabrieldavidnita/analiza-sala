# analiza-sala — starter

Proiect de exersat, pe datele unei săli de sport. Exercițiile sunt în `resurse/exercitii-analiza-sala.pdf`. Cele 16 funcții din fișă sunt în `analiza.py`, în ordinea ei, cu semnăturile tipate și corpul `pass`; `main.py` le importă deja pe toate.

Datele: `membri.csv` (11 membri) și `antrenamente.csv` (30 de antrenamente). Un antrenament are doar `membru_id`; numele și abonamentul membrului se află din `membri.csv`.

**Windows (Git Bash, în terminalul din VS Code)**
```
py -3 -m venv .venv
source .venv/Scripts/activate
python main.py
```

Mediul virtual ține proiectul separat de restul calculatorului. Verificare: `which python` arată `.venv`; `python main.py` nu afișează nimic până nu scrii `print`-uri în `main()`.
