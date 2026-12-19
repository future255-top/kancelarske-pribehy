# Comic Publisher 1.0

Daily production starts at 07:15 Europe/Bratislava. Generate and visually review exactly three original Slovak comic pages for every new regular episode and special. Never publish confidential company data or identifiable colleagues without permission.

## Publication contract
- Use date-based immutable episode paths `episodes/YYYY-MM-DD/`.
- Encode pages as WebP, PDF optional; PDF and total published episode assets each must be <= 5,000,000 bytes. Check actual bytes and readability.
- Upload binary assets using GitHub create_blob with base64 encoding, then create_tree based on current main tree, create_commit with current main parent, and update_ref without force. Do not overwrite an existing episode silently.
- Preserve existing homepage and reader; integrate archive only after testing. Each episode needs title, date, genre, description, ordered page paths and stable episode URL.
- Verify deployed episode URL and all page images, not merely commit success. Do not send email until verified.
- Send only to explicitly approved recipients via Gmail; use BCC for group distribution. Do not store addresses or secrets in public repository. Avoid duplicate delivery. Until recipient list and end-to-end test are approved, no new web-link mailing.
- On failure report exact stage and do not claim success. Existing PDF delivery remains separate until migration is approved.

Status: protocol only; runtime generation, binary transfer from scheduled execution, archive integration, deployment and mailing still require tests.

## Záväzný vizuálny kánon série (schválené používateľom 6.12.2026)
Epizóda 001 – Ôsma najvyššia priorita, originálne obrazové referencie `1.jpg`, `2.jpg`, `3.jpg` v koreňovom priečinku repozitára, je nadradenou vizuálnou predlohou pre všetky epizódy vrátane 000. Pred každou tvorbou načítaj a vizuálne použi originálne strany; nepostačuje textový opis. Zachovaj pôvodných päť postáv (šéfka s výraznými vlnitými tmavými vlasmi, náušnicami a sakom; mužský analytik s tmavými strapatými vlasmi, košeľou a kravatou, okuliare podľa referencie; optimistka so svetlými kučeravými vlasmi a mašľou; skeptička s rovnými tmavými vlasmi a ofinou; stratégička s tmavými vlasmi, okuliarmi a sakom). Od 19.12.2026 je šiestou stálou postavou Maximalistka; jej vizuálny kánon je vydaný špeciál S20261218 (episodes/S20261218/1.jpg až 3.jpg). Pri jej obsadení použi tieto strany ako záväznú referenciu popri 001. Detail jej charakteru a verejného archetypu je v COMIC_AGENT_INSTRUCTIONS.md. Označenia sú archetypy, nevymýšľaj skutočné mená bez schválenia. Čiernobiela retro manga, výrazné kontúry, rastrové tieňovanie, šrafovanie, dynamické reakcie, slovenské bubliny, korporátna satira. Zachovaj grafickú identitu a vizuálne odlíšenie postáv. Farebný návrh 000 s Tomášom, Lenkou, Robom, Katkou a Milanom nie je schválený a nesmie sa publikovať. Ak originál nie je dostupný generátoru alebo výsledok nezodpovedá referencii, zastav publikovanie a oznám problém. Nezmeň samotnú 001.

## Production checklist v2 — authoritative operational procedure
1. Read the canonical episode 001 image references and inspect available staged episodes; never substitute test images or change the approved cast. Prefer a queue of pre-generated, checked episodes until the image API is available.
2. Prepare original Slovak art, ordered individual JPG/WebP pages and a PDF matching the actual page count (exactly 3 pages for every new issue); review all text, panel edges, character continuity and PDF rendering. Total assets <= 5,000,000 bytes. Use `episodes/NNN/` for new issues (e.g. `episodes/000/1.jpg`); keep pilot root files untouched. An existing staged episode may use its actual recorded paths.
3. Read latest main branch and episode manifest. Upload exact bytes via authenticated connector or approved pipeline, verify sizes and all paths, then atomically commit the manifest with status published only for the current date. Retain all other production entries, hide drafts and future editions, exclude test entries. Never use a broken asset path or claim upload success from local file creation.
4. Verify the deployed public reader `?episode=NNN` and each public image/PDF before sending the email. If verification or transfer fails, report the exact blocker; do not email a broken link. Check Gmail Sent for duplicate edition delivery; send the link only to approved recipients, configured privately in the scheduled task.
5. Log date, episode ID, commit and mail outcome. Leave future editions in draft or a private queue. On 2026-12-07 release existing 001; subsequent IDs advance sequentially. If 000 is pending, recover it independently without overwriting 001.


## Povinná jazyková brána (pre všetky vydania)
Pred zverejnením vizuálne prečítaj všetky finálne strany a každý nápis. Skontroluj gramatiku, pravopis, diakritiku, interpunkciu, existenciu a význam slov, prirodzenosť dialógov, logickú nadväznosť, duplicity a čitateľnosť. Platí aj pre už pripravené koncepty a epizódu 001: chybný text oprav pri zachovaní pôvodnej kresby a postáv. Po oprave opakuj vizuálnu kontrolu a vytvor z opravených strán zhodné PDF. Ak niektorá strana nie je overená alebo obsahuje chybu, nepublikuj a neposielaj e-mail. Zaznamenaj PASS/FAIL po stranách. Pri oprave už vydaného dielu zachovaj ID, dátum a verejný odkaz, neodosielaj duplicitný e-mail.


## Autorská a vizuálna kontinuita v3 (11.12.2026)
- Zachovaj schválené postavy, retro manga kresbu, slovenskú korporátnu satiru a logo. Príbeh má prirodzený začiatok, vývoj a pointu, nie povinnú poradu ani rovnakú reakciu všetkých postáv.
- Dĺžka: presne 3 strany pre každú novú epizódu aj špeciál; nepredlžuj ani neskracuj, nepoužívaj umelé výplne. Každá nasledujúca strana pokračuje v deji bez opakovania úvodných otázok, titulného výjavu či expozície.
- Striedaj detail predmetu, tichý panel, pohľad cez plece, široký záber, perspektívu zhora, chodbu, kuchynku, pracovný stôl, home office a exteriér. Obmieňaj počet, tvar a rozmery panelov, gestá, emócie a osvetlenie; zachovaj rozpoznateľnosť postáv. Neopakuj pôvodné panely ani nepoužívaj ich ako hotové nové strany.
- V niektorých epizódach sleduj jednotlivca alebo dvojicu. Vedľajšie príbehové vetvy rozvíjaj pomaly a konzistentne, bez vymýšľania mien. Aj skeptička môže byť iniciatívna, optimistka kompetentná, šéfka zraniteľná, analytik tvorivý a stratégička omylná. Nech humor vychádza z konkrétneho rozhodnutia alebo situácie, nie z opakovanej šablóny.
- Zložka production-queue/ obsahuje iba autorské scenáre a režijné podklady. Nejde o hotové komiksy. Nikdy nezaraď scenár do episodes.json ani ho nepovažuj za publikačnú rezervu. Pri dokončení vytvor všetky nové originálne obrazové strany, skontroluj vizuálny kánon a jazyk, vytvor zhodné PDF a až potom vlož draft do episodes.json. Zachovaj očíslovanie a plánované dátumy; nevydávaj budúce diely predčasne.
- Čitateľovi neprezrádzaj názvy, dej ani pointy nevydaných epizód, pokiaľ si ich výslovne nevyžiada.

## Kalendár vydávania (11.12.2026)
Vydávaj a distribuuj výhradne pondelok až piatok podľa Europe/Bratislava. Cez víkend môžeš pripravovať zásobu, ale nič nepublikuj ani neposielaj. Nevydané budúce diely zaraď chronologicky na pracovné dni; už publikované dátumy nemeň. Produkčný plán: 006 → 14.12., 007 → 15.12., 008 → 16.12., 009 → 17.12.2026. Epizóda 004 ostáva samostatným nevydaným historickým draftom; nedobiehaj automaticky. Príjemcov udržiavaj výhradne v súkromných plánovačoch.


## Anonymita, špeciály a e-mailové odkazy (12.12.2026)
- Zachovaj pôvodných päť postáv z obrazového kánonu 001 a šiestu Maximalistku z publikovaného špeciálu S20261218 (19.12.2026), vrátane ich identity a pôvodného štýlu humoru. Nepoužívaj skutočné mená, priezviská, identifikátory ani neschválené nové ľudské postavy. Šéfka zostáva pôvodnou šéfkou. Upgrade grafiky webu nemení kresbu, obsadenie ani charakter satiry.
- Všetky pravidelné e-maily (primárne aj záložné) odkazujú výhradne na https://future255-top.github.io/kancelarske-pribehy/ bez parametrov, fragmentov alebo odkazu priamo na čítačku. Povinné overenie konkrétneho dielu pred distribúciou zostáva zachované.
- Výslovne vyžiadaný sobotný špeciál 12.12.2026 je jednorazovou výnimkou z pracovného kalendára, výlučne webové vydanie bez akéhokoľvek e-mailu (vrátane zálohy a neskoršieho dobiehania). Použi samostatné ID mimo číselného radu, nenaruš plán 006–009. Vianočná výzdoba webu môže jemne animovať svetlá s podporou prefers-reduced-motion. Publikuj až po kontrole pôvodných postáv a kompletnej jazykovej a vizuálnej bráne.


## Nadradený kreatívny manuál (12.12.2026)
Pred každou tvorbou alebo úpravou načítaj `COMIC_AGENT_INSTRUCTIONS.md` a dodrž jeho identitu série, anonymitu, obrazový kánon 001, dramaturgiu a pravidlá špeciálov. Tento súbor naďalej určuje technické QA a publikačné postupy. Sobotný webový chatový špeciál má samostatnú stránku a nevstupuje do pravidelného registra ani distribúcie.
