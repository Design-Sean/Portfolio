# Portfolio – plan

Statisk portfoliosida i HTML och vanlig CSS, byggd efter Figma-filen
[Portfolio](https://www.figma.com/design/ueukB8JlYo91mm6ys98ono/Portfolio?node-id=22-1193).
Designen finns i två storlekar: **Desktop 1440 px** och **Mobil 375 px**.

## Beslut

| Område | Beslut |
| --- | --- |
| Repo | Lokalt git-repo med en commit för planen och sedan en per steg. Efter varje steg synkas filerna till Portfolio-mappen tillsammans med `portfolio.bundle`, som innehåller hela git-historiken (se "Git i Portfolio-mappen" nedan). |
| Teknik | Bara HTML och CSS, inget JavaScript. |
| Färgläge | Light och Dark mode från Figmas samling Color, kopplade till enhetens inställning med `prefers-color-scheme`. Dark är grundläget. |
| Typsnitt | `"Helvetica Neue", Helvetica, Arial, sans-serif` (exakt på Mac/iOS). |
| Brytpunkt | Mobillayout under 768 px, desktoplayout från 768 px. Texten skalar flytande så att den blir exakt som i Figma vid 375 px och 1440 px. |
| Över 1440 px | Innehållet centreras med maxbredd 1440 px (Figmas `Grid/Design-size`). |
| Bilder | Exporteras från Figma, sparas optimerade i `images/`, och alla får alt-texter (kräver en annotation i Figma). |
| Länkar | Case/About/Contact i menyn hoppar till rubrikerna i footern (enligt annotationen i Figma). Case-namnen får `href="#"` tills case-sidor finns. Mejl blir `mailto:`, telefon blir `tel:`, LinkedIn öppnas i ny flik. |
| Kodstil | Semantisk HTML, mobile-first CSS, BEM-klassnamn, `rem`, och Figmas variabler som CSS custom properties. |

## Design-tokens från Figma

| Token | Mobil | Desktop |
| --- | --- | --- |
| Bakgrund / text | Dark: `#000` / `#fff`, Light: `#fff` / `#000` (följer enhetens inställning) | samma |
| Kolumner | 6 | 12 |
| Gap och sidmarginal | 8 px | 16 px |
| Avstånd mellan sektioner | 32 px | 32 px |
| Heading (Regular) | 40 px | 64 px |
| Subheading (Regular/Bold) | 24 px | 32 px |
| Body | 16 px | 20 px |
| Länk liten (meny) | 16 px | 20 px |
| Hörnradie bildkort | 16 px | 32 px |
| Radhöjd | 1.3 | 1.3 |

## Filstruktur

```
Portfolio/
├── index.html
├── css/
│   └── style.css
├── images/
├── PLAN.md
└── README.md
```

## Steg

Varje steg avslutas med en commit och en avstämning med dig innan nästa steg.

- [x] **0. Plan och repo:** frågor, beslut, den här planen, `.gitignore`.
- [x] **1. Grundstruktur:** `index.html` med semantiskt skelett (`header`, `nav`, `main`, `footer`) och alla texter på plats. `css/style.css` med reset, tokens som CSS-variabler, typsnitt och grundtypografi.
- [x] **2. Navigation:** sticky header. Desktop med namn till vänster och Case/About/Contact till höger. Mobil med Menu/Close som fäller ut menyn med stora länkar och en linje under, helt utan JS. Hover- och fokuslägen enligt Link-komponenten. Ankarlänkar med `scroll-margin` så att rubrikerna inte hamnar under den sticky headern.
- [x] **3. Bilder:** exportera de fem bilderna (KISK, Thinking About Death, Spike Brewery, Swedish Taco, dörren), optimera dem (WebP plus `srcset` i två storlekar) och skriv alt-texter. *Just nu i 1x (samma pixelstorlek som i Figma). Kan bytas mot 2x-exporter för skarpare bild på Retina-skärmar.*
- [x] **4. Hero:** rubriken "Digital Designer based in Gothenburg" och bildrutnätet. Desktop har 12 kolumner (16:9 över hela bredden, 4:5 och 1:1 sida vid sida, sedan 1:1 över 4 och 8 kolumner). Mobil har 6 kolumner med samma ordning. Bilderna får `aspect-ratio`, `object-fit: cover` och hörnradie.
- [x] **5. Footer:** Case, Contact, Educ och About i rutnät. På desktop ligger Case i kolumn 1–2 med listan i 3–5, Contact och Educ i 7–8 med innehållet i 9–11, och About med två textspalter. På mobil ligger allt i en spalt. Länkar för `tel:`, `mailto:` och LinkedIn.
- [x] **6. Responsivitet:** brytpunkt vid 768 px, flytande typografi med `clamp()`, och test på 375, 768, 1024, 1440 och 1920 px. Över 1440 px centreras header, hero och footer med maxbredd 1440 px.
- [x] **7. Kontroll och finslipning:** jämförelse sida vid sida mot Figma (375 och 1440), HTML/CSS-validering, tillgänglighet (fokusramar, alt-texter, kontrast, `prefers-reduced-motion`) och `README.md`. *HTML kontrollerad lokalt (ingen online-validator).*

## Git i Portfolio-mappen

`portfolio.bundle` innehåller alla commits. Kör det här i Terminalen från Portfolio-mappen.

Första gången:

```sh
git init -b main && git fetch portfolio.bundle main && git reset FETCH_HEAD
```

Efter senare steg, för att få in de nya commitsen:

```sh
git fetch portfolio.bundle main && git reset FETCH_HEAD
```

Filerna i mappen är redan uppdaterade, så kommandona flyttar bara in historiken. `git log` visar sedan alla steg.

## Avvikelser från Figma (medvetna)

- **Mobil-footern** har fast höjd (1248 px) med `overflow: clip` i Figma, så slutet av About-texten klipps bort. På sajten får footern växa så att hela texten syns. Av samma anledning har About-blocken sin naturliga höjd, så det andra stycket börjar ca 9 px högre än i Figma.
- **Mobilmenyn** visas öppen på mobil-ramen i Figma. På sajten är den stängd vid sidladdning (läget `Open=False` från komponenten) och öppnas med Menu.
- **Hover-färgen** är `#0d00ff` i Figma. I Light mode används den som den är (8,53:1 mot vitt). I Dark mode ger den bara 2,46:1 mot svart, så där används `#6c63ff`, samma nyans men ljusare (4,87:1, klarar WCAG AA).
