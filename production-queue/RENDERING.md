# Renderovanie komiksov – produkčný návod

Tento manuálne spúšťaný workflow používa platené OpenAI Image API. Žiadne volania sa nespustia bez manuálneho Run workflow. API účtovanie je oddelené od ChatGPT. Pridaj samostatný projektový API kľúč iba do Settings → Secrets and variables → Actions → New repository secret s názvom OPENAI_API_KEY. Nikdy ho nevkladaj do kódu ani chatu. Môže byť potrebná verifikácia API organizácie. 

V Actions otvor Generate comic reserve, Run workflow, vyber 007 na prvý test. Po úspešnej kontrole môžeš vybrať ďalšie diely; all spracuje všetky tri iba ak ešte neexistuje žiadny kandidát. Existujúci kandidát sa neprepisuje a nevyvolá platené generovanie. Ak zlyhá platený krok, nepúšťaj ho naslepo opakovane.

Generátor načíta všetky tri kanonické referencie 001 a pripravené storyboardy, vytvorí nové JPG, zostaví PDF bez opätovného kódovania JPG, overí počet strán, bajtovú zhodu vložených obrázkov a limit 5 MB za všetky JPG a PDF. Uloží kandidátov do production-render/NNN/ s qa.json. Nevydáva epizódy, nemení episodes.json a neposiela e-mail.

Konečná brána: editor musí vizuálne prečítať každú bublinu a skontrolovať výrazy, postavy, panely, kvalitu a zhodu s príbehom. Ak niečo neprejde, oprav konkrétnu stranu a znovu vytvor PDF. Až pri PASS prenes overené súbory do episodes/NNN/ a zaraď draft do registra so správnym pracovným dátumom. Zachovaj SHA a overiteľný záznam kontroly. Repozitár je verejný, takže ani kandidáti nie sú súkromné súbory; iba nie sú v čitateľskom rozhraní.

Stav: implementácia pripravená, živý test API zatiaľ nevykonaný.
