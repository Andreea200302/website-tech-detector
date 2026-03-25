Soluția este construită sub forma unui sistem de analiză bazat pe reguli (rule-based), care inspectează:conținutul HTML, header-ele HTTP, anumite pattern-uri specifice tehnologiilor web

Pentru fiecare tehnologie detectată, sistemul oferă și o dovadă (proof) care explică de ce s-a ajuns la acea concluzie.

Procesul este împărțit în mai multe etape:

1.Colectarea datelor(scraper.py): pentru fiecare domeniu se face un request HTTP către site și se extrag HTML-ul paginii, header-ele HTTP și structura DOM folosind BeaurifulSoup

2.Detectarea tehnologiile(detectors.py): se face pe baza unor reguli simple (pattern matching) cum ar fi: 

CMS:
- WordPress: dacă există wp-content în HTML
- Shopify: dacă există cdn.shopify

Framework-uri JavaScript:

- Next.js: căutăm _ _NEXT_DATA_ _ 
- Vue.js: căutăm data-v- sau _ _vue_ _

Anlytics:

- Google Analytics: dacă gasim gtag() sau google-analytics.com
- Hotjar: dacă găsim hotjar.com

și așa mai departe cu Payments, LiveChat, Email Marketing și Security

3.Rezultatele sunt salvate în output.json

4.Analiza rezultatelor (summary.py): calculează numărul total de tehnologii detectate (450) și cele mai frecvente tehnologii

Limitări: detectarea se bazează doar pe HTML și headere HTTP, se analizează doar homepage-ul, unele tehnologii sunt ascunse

Pentru a scala soluția la milioane de domenii putem folosi un sistem distribuit. În loc ca procesarea să fie secvențială, domeniile ar fi împărțite în task-uri independete și distribuite către mai multi workers.

Pentru a identifica tehnologii noi în viitor este necesară o abordare bazată pe analiză de pattern-uri. Tehnologiile noi pot fi identificate prin pattern-uri comune între mai multe site-uri. După identificare, aceste pattern-uri pot fi validate manual și adăugate ca reguli noi în sistemul de detecție.