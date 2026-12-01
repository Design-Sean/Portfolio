# Portfolio – Sean Axelsson Smith

Statisk portfoliosida i HTML och vanlig CSS (inget JavaScript), byggd efter
Figma-filen [Portfolio](https://www.figma.com/design/ueukB8JlYo91mm6ys98ono/Portfolio?node-id=22-1193).

## Kör lokalt

Öppna `index.html` direkt i webbläsaren, eller starta en enkel server från mappen:

```sh
python3 .claude/dev-server.py 8080
```

Gå sedan till <http://localhost:8080>. Servern skickar `Cache-Control: no-store`,
så att webbläsaren alltid hämtar senaste versionen av HTML och CSS
(annars kan t.ex. Safari visa en gammal `style.css`).
Den används också av förhandsvisningen i Claude (`.claude/launch.json`).

## Filer

| Fil | Innehåll |
| --- | --- |
| `index.html` | Hela sidan: navigation, hero med bildrutnät, footer. |
| `css/style.css` | Tokens från Figma som CSS-variabler, reset, navigation, hero, footer. Mobile first med brytpunkt vid 768 px. |
| `images/` | Bilderna som WebP i två storlekar, med `srcset`. |
| `PLAN.md` | Beslut, design-tokens, stegen och medvetna avvikelser från Figma. |

## Responsivitet

- **Under 768 px:** mobillayout med 6 kolumner och en Menu-knapp som fäller ut menyn (en dold checkbox, inget JS).
- **Från 768 px:** desktoplayout med 12 kolumner.
- **Typografi:** skalar flytande med `clamp()` och blir exakt som i Figma vid 375 och 1440 px.
- **Över 1440 px:** innehållet centreras med maxbredd 1440 px.
- **Ljust/mörkt läge:** följer enhetens inställning (`prefers-color-scheme`) med färgerna från Figmas Light och Dark mode. Utan inställning visas Dark mode.

## Kontroll

- Jämfört mot Figma vid 375 px (meny öppen) och 1440 px: höjden på header och hero stämmer inom 0,5 px.
  Mobil-footern är längre än i Figma eftersom hela About-texten visas (se `PLAN.md`).
- HTML-struktur kontrollerad: inga dubbla id, alla ankarlänkar har mål, alla bilder har alt-text, `width` och `height`.
- Tillgänglighet: semantiska landmärken (`header`, `nav`, `main`, `footer`), synlig fokusram,
  menyn går att öppna med tangentbordet, mjuk scroll bara utan `prefers-reduced-motion`,
  och LinkedIn-länken säger till skärmläsare att den öppnas i ny flik.
- Kontrast: texten ger 21:1 i båda lägena. Hover-färgen är `#0d00ff` i Light mode (8,53:1)
  och `#6c63ff` i Dark mode (4,87:1), eftersom Figmas `#0d00ff` bara ger 2,46:1 mot svart.
