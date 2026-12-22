# Effektivitet och effektiviseringskrav

Ei mäter lokalnätsföretagens kostnadseffektivitet med DEA (Data Envelopment Analysis) och räknar om den uppmätta
effektiviseringspotentialen till ett årligt effektiviseringskrav på de påverkbara kostnaderna, som lägst 1 procent
och som högst 1,82 procent. Här står hur mätningen och omräkningen går till, var Ei beskriver dem, vad som inte är
entydigt och vad ett case kan anta i stället. Läs filen när frågan gäller ett företags effektivitet eller
förebilder, ej jämförbara företag, varför kravet blev som det blev eller vad en annan metod i mätningen skulle ge.

Metoden står i Ei:s beslutsbilaga 9, Effektiviseringskrav för lokalnätsföretag, tillsynsperioden 2024–2027. Avsnitt
och sidor nedan gäller den bilagan när inget annat dokument nämns.

## Metoden i tre led

1. Effektivitetsmätningen jämför varje företags kostnader med vad de andra företagen klarar samma produktion för.
   Den ger en effektivitet på högst 100 procent; effektiviseringspotentialen är det som fattas upp till 100.
2. Testet för supereffektivitet tar ut de företag som inte är jämförbara med de övriga. Mätningen görs om utan dem
   tills inget företag till faller ut.
3. Potentialen räknas om till ett krav per år. Ett företag som inte är jämförbart får det lägsta kravet.

Kravet minskar sedan de påverkbara kostnaderna i intäktsramen; hur det tillämpas står i lopande-kostnader.md.

## Vad mätningen jämför

### Kostnaderna

Resursåtgången mäts med två kostnader per företag, båda i 2022 års prisnivå (avsnitt 1.2.1, s. 9, och avsnitt 2,
s. 12):

- de påverkbara kostnaderna (OPEXp): medelvärdet 2018–2021 ur årsrapporterna, kompletterat med inrapporteringen
  av löpande kostnader;
- kapitalkostnaden (CAPEX) för periodens första år, 2024: räknad ur den rapporterade kapitalbasen med
  anläggningarnas ålder 2024, investeringar och utrangeringar 2023 och 2024, och kalkylräntan 4,53 procent för
  alla företag.

De opåverkbara kostnaderna ingår inte. Underlaget är det som var känt för Ei den 15 januari 2024 (s. 13); det ett
företag har rapporterat in senare finns inte med.

Här tar en generalist lätt fel: kostnaderna i mätningen är de Ei använde, och de följer inte med när ett case antar
något annat om kalkylräntan, kapitalkostnaden eller de påverkbara kostnaderna. En annan kalkylränta syns i
kapitalkostnaden och i intäktsramen, men effektiviteten och effektiviseringskravet står kvar. Säg det när
användaren väntar sig att en annan ränta också ska ändra företagets effektivitet.

Ett case kan låta mätningen ta de två kostnaderna summerade, som totex, i stället för var för sig. Det är inte
Ei:s: totex ingår inte i Ei:s mätning för 2024–2027, och summan är den enklaste tänkbara, de påverkbara kostnaderna
plus kapitalkostnaden och inget mer. Den är med avsikt inte samma sak som de totala kostnader som
effektiviseringskravet kan läggas på i ett case (lopande-kostnader.md). Ett företag som saknar en av de två
kostnaderna saknar också totex, så mätningen saknar underlag för samma företag i båda fallen.

### Produktionen

Produktionen mäts med fem variabler, medelvärden av årsrapporterna 2018–2021 för att inget enskilt år ska få för
stort genomslag (avsnitt 1.2.2, s. 10, och avsnitt 2, s. 12). De är desamma som för 2016–2019 och 2020–2023:

- antal abonnemang i uttagspunkt;
- antal nätstationer;
- levererad energi på lågspänning (MWh);
- levererad energi på högspänning (MWh);
- effekt mot överliggande nät (MW): det högsta värdet av abonnerad och uttagen effekt.

Ett case kan lägga till ledningslängden som sjätte variabel, eller välja bort någon av de fem. Ledningslängden är
den totala längden luftledning och jordkabel i kilometer, som medelvärde 2018–2021 ur den tekniska delen av
företagens särskilda rapport; alla företag har ett värde för alla fyra åren. Den ingår inte i Ei:s mätning, och
ingen text från Ei säger hur Ei skulle ha behandlat den. En mätning med ledningslängd är alltså användarens
antagande, inte en variant som Ei har beskrivit.

Ei rättade några inrapporterade uppgifter före beräkningen. Två rättelser rör ledningslängden: Kristinehamn 2019
(1 100 km i rapporten, 1 000 km i beräkningen) och Ljusdal 2018 (807 km i rapporten, 817 km i beräkningen). Ei har
inte publicerat dem; värdena är de som återger Ei:s egna normer för nätförluster och leveranskvalitet närmast.
Medelvärdet blir då 1 025,75 km för Kristinehamn (1 050,75 utan rättelsen) och 826,5 km för Ljusdal (824,0 utan).
Rättelserna rör bara ett case som väljer ledningslängden; Ei:s fem variabler är orörda. Nämn dem när användaren
undrar varför ett tal skiljer sig från det företaget rapporterade, och kalla dem inte fel i Ei:s tal. Grunden är
att uppgifter som saknas eller är uppenbart bristfälliga ska uppskattas utifrån vad som är skäligt (Ei:s
föreskrifter EIFS 2023:6, 3 kap. 1 §) och att Ei får använda data av högre kvalitet än de rapporterade (Ei:s
beslutsbilaga 4, s. 2).

Variablerna ur årsrapporterna finns för fler år än mätningen läser, per redovisningsenhet, i den särskilda
rapportens tekniska del och resultaträkningen som beskrivna tabeller för en egen analys (egen-analys.md). Där står
Ei:s uppgifter som de rapporterades, utan rättelserna ovan.

## Mätningen

Mätningen är inputorienterad och görs under konstant skalavkastning (avsnitt 1.1, s. 6–7, avsnitt 1.3, s. 10, och
4, s. 14). För varje företag söks den minsta faktor som företagets kostnader kan skalas med och ändå nås av en
kombination av de andra företagens utfall. Företaget ingår inte självt bland dem det jämförs med, så faktorn kan
bli större än 1. Det talet är supereffektiviteten. Effektiviteten är supereffektiviteten, dock högst 1, och
effektiviseringspotentialen är 1 minus effektiviteten (avsnitt 4.1, s. 17). Ei:s skäl för konstant skalavkastning
står i avsnitt 1.3; läs dem där när frågan gäller varför.

Ett case kan anta variabel, icke-ökande eller icke-minskande skalavkastning. Ei har ingen text om hur det skulle
gå till, så ordningen är Regumetricas: testet för ej jämförbara företag görs alltid under konstant skalavkastning
med Ei:s kriterium, och de företag som är kvar mäts sedan en gång till under den antagna skalavkastningen. Vilka
företag som är ej jämförbara beror alltså inte på skalavkastningen. Med konstant skalavkastning görs ingen andra
mätning, och resultatet är Ei:s.

Under variabel och icke-ökande skalavkastning kan det hända att ingen kombination av de andra företagen når ett
företags produktion utan att skalas upp. Det företaget räknas då som fullt effektivt, med potentialen noll, och
har ingen supereffektivitet. Säg varför när ett sådant företag kommer upp: det är effektivt för att jämförelse
saknas under den skalavkastningen, inte för att mätningen har funnit dess kostnader låga.

## Ej jämförbara företag

Ei tar ut de företag som inte är jämförbara med de övriga genom testet för supereffektivitet, upprepat i omgångar
(avsnitt 1.4, s. 11). I varje omgång:

1. Varje företag som är kvar mäts mot de andra som är kvar. Det ger en supereffektivitet och en effektivitet.
2. Kvartilerna $q_{25}$ och $q_{75}$ tas på supereffektiviteten över de företagen, med linjär interpolation.
3. Ett företag vars supereffektivitet är strikt större än $q_{75} + 2\,(q_{75} - q_{25})$ är ej jämförbart och tas ut
   för gott. Det är kriteriet (avsnitt 1.4, s. 12).
4. Togs något företag ut görs en ny omgång utan det. Testet är klart när en omgång inte tar ut något; antalet
   omgångar är inte bestämt i förväg (avsnitt 1.4, s. 11, och 4, s. 14).

Kvartilerna tas på samma tal som jämförs med gränsen, supereffektiviteten. Så beskriver Ei kriteriet i
konsekvensutredningen inför 2028–2031 (avsnitt 7.5.1, fotnot 237, s. 228). Räkneexemplet i bilagan tar dem i stället
på effektiviteten, som är högst 1 (avsnitt 4.1, s. 16–17). För 2024–2027 ger de två läsningarna samma omgångar och
samma ej jämförbara företag, eftersom den övre kvartilen ligger under 1 i varje omgång. I ett case där den når 1,
till exempel med en högre övre kvartil eller andra variabler, kan de skilja sig. Ett företag som inte går att mäta
mot de andra har en oändlig supereffektivitet och faller därför ut i kriteriet. Under konstant skalavkastning händer
det bara när företaget har en produktion som inget annat företag i jämförelsen har, eller en kostnad som är noll.

För 2024–2027 är tre av de 148 företagen ej jämförbara (avsnitt 1.4, s. 11). I nuvarande reglering är det
Sörbylunds Elnät HB (REL00965), som faller ut i den andra omgången, Övik Energi Nät AB (REL00257), som faller ut
i den första, och Carlfors Bruk E Björklund & Co KB (REL00024), som har en kostnad som är noll och faller ut i den
första. Ett företag kan alltså falla ut först i en senare omgång, när ett annat har tagits ut; därför räcker det
inte att göra testet en gång.

Ett ej jämförbart företag har ingen effektivitet och ingen potential. Det har alltså varken visat sig effektivt
eller ineffektivt; det står utanför jämförelsen, och det får det lägsta effektiviseringskravet (avsnitt 1.4,
s. 11, och avsnitt 3, s. 14).

Två andra slags företag behandlas på samma sätt, utan att Ei har någon text om saken. Ett företag som saknar
underlag för någon av de variabler mätningen använder räknas som ej jämförbart redan före den första omgången;
saknas bara en variabel som mätningen inte använder räknas företaget som fullständigt. Detsamma gäller ett företag
som caset utesluter ur jämförelsen för hand; Ei utesluter inget företag på det sättet. Det är användarens
antagande och inte testets utslag. Underlaget kallar också ett sådant företag ej jämförbart, men säg det som det
är: uteslutet för hand, användarens antagande, och därför med det lägsta kravet.

## Det som är entydigt och det som inte är det

Effektiviteten, supereffektiviteten, vilka företag som är ej jämförbara och i vilken omgång, och allt som räknas
vidare ur dem är entydigt: potentialen, kravet och intäktsramen.

Förebilderna med sina andelar i jämförelsen, variablernas vikter och slacken är det inte. När flera kombinationer
av företag ger exakt samma effektivitet har optimeringen flera lika goda lösningar, och vilken av dem som visas
beror på programmet som löser den. Säg det när du visar förebilder eller vikter, till exempel "förebilderna är en
av flera lika goda lösningar; effektiviteten är densamma", och bygg ingen slutsats på att just ett visst företag
är förebild eller på hur stor en vikt är.

För ett fullt effektivt företag är förebilderna de företag som omsluter det när det självt står utanför
jämförelsen. Ei har inte lämnat ut förebilder, vikter eller slack. De som visas är räknade i Regumetrica, för
nuvarande reglering och för caset, och ska inte redovisas som Ei:s.

## Från potential till krav

Kravet räknas ur potentialen i fem steg (avsnitt 3, s. 13–14, med räkneexemplet i avsnitt 4.2, s. 18):

1. Potentialen begränsas till högst 30 procent (avsnitt 3, s. 14).
2. Den multipliceras med den andel som ska realiseras under perioden: periodens 4 år delade med realiseringstiden
   8 år, alltså 50 procent (avsnitt 3, fotnot 10, s. 13).
3. Den multipliceras med kundernas andel av den realiserade effektiviseringen, 50 procent (avsnitt 3, s. 13). Det
   ger kravet för hela perioden.
4. Kravet per år är det geometriska medelvärdet över periodens fyra år: 1 plus periodens krav, upphöjt till en
   fjärdedel, minus 1. Ett krav på 5 procent för perioden blir ungefär 1,23 procent per år (avsnitt 4.2, s. 18).
5. Kravet per år är lägst 1 procent (avsnitt 3, s. 14, och avsnitt 4.2).

De två halveringarna, i det andra och det tredje ledet, är olika saker och ändras var för sig: den första säger hur fort potentialen
ska realiseras, den andra hur det som realiseras delas mellan kunderna och företaget. Och årskravet är inte
periodens krav delat med fyra.

Det högsta kravet följer av stegen: 30 procents potential, halverad två gånger och räknad per år, ger
1,8245 procent per år. Det är talet beräkningen använder; Ei skriver 1,82 procent (avsnitt 3, s. 14).

Det lägsta kravet läggs på kravet per år och inte på potentialen. Ett företag med en effektivitet från omkring
83,76 procent och uppåt får därför exakt 1 procent, ett företag med 70 procent eller lägre får det högsta kravet,
och bara däremellan följer kravet effektiviteten. I nuvarande reglering har 82 av de 148 företagen det lägsta
kravet, de tre ej jämförbara inräknade, och 13 det högsta.

Av det följer sådant som är lätt att förklara fel. Med Ei:s värden ändrar en ändrad effektivitet inte kravet för
ett företag som ligger kvar över 83,76 procent eller under 70, så ett case som flyttar effektiviteten för många
företag kan ändra kravet för betydligt färre. Kundernas andel och realiseringstiden flyttar det högsta kravet men
inte det lägsta, som är ett eget antagande. Och ett ej jämförbart företag har det lägsta kravet oavsett kundernas
andel och skalavkastningen: Sörbylunds Elnät HB har 1,00 procent per år både i Ei:s beslut och i nuvarande
reglering, och behåller det i ett case med variabel skalavkastning och 45 procents kundandel, där det högsta
kravet sjunker från 1,82 till 1,65 procent. "Kravet sjönk eftersom effektiviteten steg" är alltså aldrig
förklaringen för ett ej jämförbart företag.

## Vad ett case kan anta

Benämningar, standardvärden och gränser hämtar du ur verktyget för antaganden innan du skriver caset. I sak går
det här att anta i effektivitetsmätningen:

- kostnaderna var för sig, som hos Ei, eller summerade som totex;
- vilka produktionsvariabler som ingår: Ei:s fem och ledningslängden, minst en av dem;
- skalavkastningen: konstant som hos Ei (avsnitt 1.3, s. 10), variabel, icke-ökande eller icke-minskande;
- kriteriet för ej jämförbara företag: den nedre och den övre percentilen, 25 och 75 hos Ei, och multiplikatorn,
  2 hos Ei (avsnitt 1.4, s. 12);
- företag som utesluts ur jämförelsen för hand.

Och i omräkningen till krav:

- den högsta nivån för potentialen, kundernas andel, realiseringstiden i hela år och det lägsta kravet per år;
- ett intervall för kravet per år, i stället för den högsta nivån för potentialen och det lägsta kravet.

Med intervallet räknas periodens krav ur potentialen utan begränsning, med samma realiseringstid, kundandel och
geometriska medelvärde som i Ei:s metod, och kravet per år hålls sedan mellan intervallets nedre och övre ände. Ett
ej jämförbart företag får den nedre änden. Intervallet är Regumetricas metod och utgår från Ei:s regel i avsnitt
3; Ei har ingen text om det. Ei:s egen regel motsvarar intervallet 1–1,8245 procent.

Gränser finns bara där räkningen annars går sönder, aldrig för att ett värde är osannolikt. Percentilerna ligger
mellan 0 och 100, realiseringstiden är minst 1 år eftersom perioden delas med den, intervallets nedre ände får
inte ligga över den övre, och ett kriterium som lämnar färre än två företag kvar i jämförelsen går inte att räkna.
Allt annat räknas som det ges. En kundandel över 100 procent eller under noll stoppas alltså inte i förväg: fråga
användaren om det var avsikten innan du räknar. En negativ kundandel kan dessutom göra 1 plus periodens krav
negativt för något företag; då saknar årskravet värde, och beräkningen avbryts och namnger företagen. Med
kundandelen noll beror kravet inte längre på potentialen.

Räcker inte antagandena, till exempel för en annan mätmetod än DEA, kan effektivitetsmätningen ersättas av en egen
metod. Då är effektiviteten, kravet och intäktsramen användarens egna tal; se egen-analys.md.
