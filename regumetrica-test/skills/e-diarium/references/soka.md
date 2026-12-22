# Att söka i e-diariet

Prövat mot e-diariet 2026-12-17 om inget annat sägs. Ei:s egen vägledning står på [sidan om
e-diariet](https://ei.se/om-oss/e-diarium) och för
[intäktsramsbeslut](https://ei.se/om-oss/e-diarium/soka-efter-intaktsramsbeslut-med-mera),
[koncessioner](https://ei.se/om-oss/e-diarium/soka-efter-eis-koncessionsbeslut) och
[nätutvecklingsplaner](https://ei.se/om-oss/e-diarium/soka-efter-natutvecklingsplaner).

## Vad sökningen läser

Sökningen når fyra saker om ett ärende: ärendenumret, ärendemeningen, och vem som är avsändare eller mottagare. Den
fjärde är klassificeringen, som väljs med --class. Den når **inte**:

- texten i handlingarna, handlingarnas rubriker eller filernas namn;
- en handlings eget nummer. 2023-101770-0012 ger inget; ta bort de fyra sista siffrorna. Kommandona case och fetch gör
  det själva;
- datum skrivna som ord, fast Ei:s vägledning säger det. Använd --from och --to, som gäller dagen ärendet
  registrerades;
- privatpersoners namn. Ei visar dem inte.

## Hur orden läses

- Alla ord måste finnas, i vilken ordning som helst. Stora och små bokstäver är detsamma. Å, ä och ö är det inte:
  goteborg ger inte Göteborg.
- Sökningen känner inte igen böjningar på ett sätt att lita på: "Brittedals" ger 197 ärenden, "brittedal" 67. Sätt en
  asterisk sist när böjningen är osäker: nätutvecklingsplan*.
- Svenska ord skrivs ihop. "rapport*" hittar inte konsultrapport; "*rapport*" gör det. Asterisken får stå först, sist
  eller på båda ställena.
- "Ord inom citattecken" söks som en fras, och ett minustecken framför ett ord tar bort ärenden med det: Brittedals
  -intäktsram.
- OR ger fel antal: Brittedals har 197 ärenden och Olofströms 205, men "Brittedals OR Olofströms" ger 224 och omvänd
  ordning 237. Gör en sökning per alternativ; skriptet tar inte emot OR.

## När träffarna är få eller fel

1. Ta bort ord. Två ord som säkert står i ärendemeningen är bättre än fem.
2. Pröva företagets redovisningsenhet i stället för namnet, och tvärtom. Koden står i ärendemeningen i många ärenden
   men långt ifrån alla, och ett företag kan ha haft flera koder och namn genom åren.
3. Pröva den beteckning Ei använde då: "förhandsreglering nättariffer" i stället för intäktsram omkring 2011,
   "linjekoncession" i äldre ärenden.
4. Byt orden mot en klassificering och en tid, och läs ärendemeningarna. Diariet använder Ei:s ord, inte alltid
   användarens: den som frågar om avkastning hittar kalkylränta, kapitalkostnader och kapitalvärdering.
5. Räkna med felstavningar i diariet. En klassificering heter "Avstämning avseende intäktram, gasnät", utan s.

Ett företag kan ha flera ärenden om samma sak. Beslutet om intäktsram 2024–2027 ligger i regel i ett ärende
registrerat i mars 2023, men samma företag kan också ha ett från december 2022, där inga handlingar är publicerade.
Titta i båda.

## Uppgifter att läsa rätt

- **Gamla ärenden** har ofta datumet 2008-01-01. Då lades de in i dagens diarium; det gamla numret står i
  ärendemeningen som "Tidigare dnr". Datumet säger alltså inte när de kom in. Diariets första ärenden är från 1991
  enligt Ei.
- **Datum** i listan är dagen ärendet registrerades. Startdatum, beslutsdatum och avslutsdatum står i ärendet och kan
  vara andra dagar.
- **Öppet** betyder att Ei inte har avslutat ärendet, inte att det saknar beslut.
- **Handlingens rubrik** är ofta "Publicering av beslut i e-diariet". Filnamnen säger mer.
- Koder som börjar på REL gäller lokalnät, RER regionnät. Ett företag kan ha båda, med ett beslut för varje.
- Ett rättat beslut ligger som en egen handling bredvid det första. Läs den senaste.
- Filerna var PDF i alla de 95 ärenden, med 308 filer, som öppnades i provet.
