# Kancelárske príbehy – web 2.2

Nahrajte index.html, episodes.json a celý priečinok episodes do koreňa existujúceho GitHub Pages repozitára. ZIP najprv rozbaľte.

Nová epizóda: vytvorte episodes/002/ s JPG stranami a PDF, pridajte záznam do episodes.json podľa 001. ID musí byť unikátne. Použite status published až po kontrole kvality. Každý súbor PDF musí mať menej než 5 000 000 bajtov. Odkaz na konkrétnu epizódu: ?episode=002. Pilot je označený draft a je verejne dostupný ako ukážka; nezverejňujte citlivý obsah.

Lokálny test: python -m http.server 8000, potom http://localhost:8000. Otvorenie HTML priamo zo súboru nemusí fungovať kvôli fetch. Automatické generovanie, commit a Gmail nie sú súčasťou tohto balíka.
