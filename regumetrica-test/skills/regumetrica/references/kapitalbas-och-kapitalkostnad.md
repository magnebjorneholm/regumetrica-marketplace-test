# Kapitalbasen och kapitalkostnaden

Här står hur Ei räknar kapitalkostnaden för 2024–2027: vad kapitalbasen innehåller, hur nuanskaffningsvärde, ålder
och livslängd ger avskrivningen och avkastningen, vad som händer med anläggningar utan åldersuppgift och hur
kalkylräntan kommer in. Läs den när frågan gäller varför ett företags kapitalkostnad är som den är, eller vad andra
livslängder, andra normvärden eller en annan ränta skulle ge.

## Vad kapitalkostnaden är

Kapitalkostnaden är kapitalförslitningen (avskrivningen) plus avkastningen på kapitalbasen. Den räknas per företag,
för varje år och för perioden 2024–2027, i 2022 års prisnivå, och är en egen post i intäktsramen.

Två saker till vilar på den. Årets avkastning på kapitalbasen är det som taket för incitamenten räknas på. Och i
alternativet där effektiviseringskravet läggs på de totala kostnaderna går periodens kapitalkostnad in i det som
kravet räknas på. Ett case som ändrar kapitalkostnaden når alltså längre än till kapitalkostnadens egen post.

## Kapitalbasen i Ei:s underlag

Kapitalbasen är det företagen rapporterade till Ei inför perioden. Den har två delar:

- Basen: anläggningarna som var i bruk när företagen rapporterade, med nuanskaffningsvärde (NUAV) i kronor och
  uppgift om när anläggningen togs i bruk.
- Förändringarna: investeringar och utrangeringar året före perioden och under perioden (2023–2027), med halvåret
  för investeringen eller utrangeringen. En utrangering står med negativt nuanskaffningsvärde. 146 av de 148
  företagen har förändringar.

Varje anläggning hör till en av 17 anläggningskategorier, och kategorin bestämmer livslängderna (tabellen nedan).

Åldern rapporteras olika noga. Anläggningar som började användas före den 1 januari 2011 rapporteras med år, senare
anläggningar med halvår (Ei:s handbok för inrapporteringen inför 2024–2027, nedan handboken, 6.3, med hänvisning
till EIFS 2023:4 4 kap. 5 §). Har en del av en anläggning förnyats rapporterar företaget anläggningen i andelar efter
när delarna togs i bruk (EIFS 2023:5 7 §; handboken 6.3.1). Metoden behöver därför ingen egen regel för delvis
förnyelse: den ser andelar med var sin ålder.

Ett företags egen kapitalbas kan ännu inte sättas i stället för Ei:s underlag. Vill användaren pröva en annan
kapitalbas är det som går att anta en skalning av normvärdena, andra livslängder per anläggningskategori eller en
annan kalkylränta.

## Så räknar Ei kapitalkostnaden

Tiden räknas i halvår. För en anläggning och ett halvår i perioden behövs nuanskaffningsvärdet, åldern (halvåret
minus halvåret då anläggningen togs i bruk), den ekonomiska livslängden $L$ i år och den reala kalkylräntan före
skatt $r$. Med $n$ menas åldern i år, avrundad uppåt till hela år, och med $N$ nuanskaffningsvärdet.

1. Under den ekonomiska livslängden, alltså så länge åldern är positiv och högst $L$ år, är avskrivningen per
   halvår $\frac{N}{2L}$ och avkastningen per halvår $\frac{r}{2} N \frac{L - (n - 1)}{L}$.
2. Efter den ekonomiska livslängden, fram till den maximala livslängden, är avskrivningen per halvår
   $\frac{N}{2n}$ och avkastningen per halvår $\frac{r}{2} \cdot \frac{N}{n}$. Det första året efter den ekonomiska
   livslängden är $n = L + 1$.
3. Efter den maximala livslängden ger anläggningen ingen kapitalkostnad.
4. En investering eller utrangering räknas från halvåret efter investeringshalvåret. Den följer samma regler som
   en anläggning i basen, med ett undantag: den räknas till tiden under den ekonomiska livslängden också innan
   åldern blivit positiv, och avkastningen är noll så länge åldern inte är positiv. En utrangering tar med sitt
   negativa nuanskaffningsvärde ut det den utrangerade anläggningen annars ger.
5. En anläggning utan uppgift om när den togs i bruk ger ingen kapitalkostnad.
6. Ett år är summan av sina två halvår och perioden summan av sina år. Kapitalkostnaden är avskrivningen plus
   avkastningen.

Det här är ingen annuitet, även om det är lätt att anta. Avskrivningen är en fast andel av
nuanskaffningsvärdet och lika stor varje år under den ekonomiska livslängden. Avkastningen räknas på den del av
nuanskaffningsvärdet som återstår vid årets början, andelen (L − (n − 1)) / L: hela värdet det första året, en
L-tedel det sista. Kapitalkostnaden för en anläggning faller alltså med åldern, och två företag med samma
nuanskaffningsvärde men olika gamla anläggningar får olika kapitalkostnad.

Kostnaden upphör inte heller när den ekonomiska livslängden är slut. Avskrivningen är då 1/(anläggningens ålder) av
nuanskaffningsvärdet (EIFS 2023:5 5 §, s. 2). De äldre föreskrifterna skrev ut bråken för anläggningar för
överföring av el: "1/41 av nuanskaffningsvärdet det första året efter den ekonomiska livslängden gått till ända,
1/42 det andra året osv." (EIFS 2015:2 5 §). Därav n = L + 1 det första året efter. Först efter den maximala
livslängden är avskrivningen noll (intäktsramsförordningen 13 §, s. 3).

Reglerna om avskrivningen står i förordningen och föreskrifterna. Regeln för vad avkastningen räknas på har
däremot ingen text från Ei: den är den regel som återger Ei:s resultat. Säg det om användaren frågar efter
lagrummet för avkastningens underlag, i stället för att hänvisa till en paragraf som inte finns.

Att en investering räknas först från halvåret efter följer av förordningen: en anläggning som börjar användas under
perioden ingår i kapitalbasen från det kalenderhalvårsskifte som följer (intäktsramsförordningen 6 §, s. 2).

## Livslängderna

Den ekonomiska och den maximala livslängden per anläggningskategori står i intäktsramsförordningens bilaga 1
(s. 6; 14 §). I ett case kan de ändras per kategori.

| Kategori | Anläggning | Ekonomisk / maximal livslängd, år |
|---|---|---|
| 1 | Andra markarbeten och byggnader, linjekoncession | 50 / 62 |
| 2 | Annan ledning, linjekoncession | 50 / 62 |
| 3 | Annan ledning, områdeskoncession | 50 / 62 |
| 4 | Annan luftledning, linjekoncession | 50 / 62 |
| 5 | It-system | 10 / 12 |
| 6 | Kabelskåp | 30 / 37 |
| 7 | Ledning 220 kV eller mer, utom luftledning, linjekoncession | 40 / 50 |
| 8 | Luftledning 220 kV eller mer, linjekoncession | 60 / 75 |
| 9 | Luftledning, områdeskoncession | 40 / 50 |
| 10 | Markarbeten och byggnader vid ledningsnät 220 kV eller mer, linjekoncession | 40 / 50 |
| 11 | Markarbeten och byggnader, områdeskoncession | 50 / 62 |
| 12 | Mätare | 10 / 12 |
| 13 | Nätstation | 40 / 50 |
| 14 | Shuntreaktor | 40 / 50 |
| 15 | Styr- och kontrollutrustning | 15 / 18 |
| 16 | Ställverk utan sekundärapparater | 40 / 50 |
| 17 | Transformator | 50 / 62 |

En längre ekonomisk livslängd sänker avskrivningen per år och låter avkastningens underlag falla långsammare; vad
det ger sammantaget för ett företag beror på hur gamla anläggningarna är, så räkna det i stället för att resonera
dig fram. Sätts den maximala livslängden under den ekonomiska finns ingen tid efter den ekonomiska livslängden, och
anläggningen ger ingen kostnad när den ekonomiska är slut.

## Hur kalkylräntan kommer in

Räntan i formlerna är den reala kalkylräntan före skatt, med den avrundning Ei gör av den (se fördjupningen om
kalkylräntan). Den står bara i avkastningen. Avskrivningen berörs inte av räntan, och avkastningen är proportionell
mot den: en annan ränta ändrar varje företags avkastning med samma faktor, medan kapitalkostnaden ändras olika
mycket beroende på hur stor del av den som är avkastning. Eftersom taket för incitamenten är en andel av årets
avkastning flyttar en annan ränta också det taket.

## Anläggningar utan åldersuppgift

Ei kan inte räkna någon kapitalkostnad för en anläggning vars ålder inte har rapporterats (handboken 6.3, s. 30). En
sådan anläggning ger därför ingen kapitalkostnad alls, varken avskrivning eller avkastning. I Ei:s underlag saknar
1 350 anläggningar i basen och 292 förändringar åldersuppgift. Undrar ett företag varför kapitalkostnaden är lägre
än nuanskaffningsvärdet ger anledning att vänta sig är det här ett av de första ställena att se efter: vilka
anläggningar som saknar ålder, per kategori, med antal och nuanskaffningsvärde.

## Normvärdena och vad en skalning betyder

Nuanskaffningsvärdet är i regel ett normvärde ur Ei:s normvärdeslista för 2024–2027 (beslutsbilaga 6). I ett case
kan normvärdena skalas med en faktor, en för alla anläggningskategorier eller en per kategori. Faktorn 1,0 är Ei:s
normvärden oförändrade.

Skalningen är ett sätt att analysera, inte något Ei gör. Den svarar på vad nuanskaffningsvärdet och
kapitalkostnaden hade blivit med andra normvärden, och tre saker bör följa med när du redovisar den:

- Den skalar alla anläggningar under den ekonomiska livslängden, också dem vars värde inte är ett normvärde. De är
  cirka 3,5 procent av basens nuanskaffningsvärde (mätt i oktober 2026).
- Förändringarna skalas också, fast de inte bär någon uppgift om värderingsmetod.
- Anläggningar som har passerat den ekonomiska livslängden skalas inte.

## Det som lätt blir fel

Effektivitetsmätningen använder inte den här kapitalkostnaden. Kapitalkostnaden i effektivitetsmätningen är Ei:s
fasta värde för 2024. Andra livslängder, en skalning av normvärdena eller en annan kalkylränta ändrar därför
kapitalkostnaden och intäktsramen men inte företagets effektivitet, och därmed inte heller effektiviseringskravet.

Ei:s egna tal för kapitalkostnaden finns i två former i underlaget: periodens kapitalkostnad i Ei:s arbetsbok med
intäktsramarna (bladet IR 2024-2027) och kapitalkostnaden per kategori och halvår, som summeras till år. För fem
företag är periodens värde större än summan av halvåren, så Ei:s periodvärde och Ei:s årsvärden går inte ihop för
dem. Ser du den skillnaden för ett företag är den Ei:s egen och inget räknefel.

## Var det står

- Intäktsramsförordningen 6 § (s. 2): en anläggning som börjar användas under perioden ingår från nästa
  kalenderhalvårsskifte. 13–14 §§ (s. 3): avskrivningen som en fast andel av nuanskaffningsvärdet, och
  livslängderna. Bilaga 1 (s. 6): livslängderna per anläggningskategori.
- EIFS 2023:5, Ei:s föreskrifter om beräkning av intäktsram, 4–5 §§ (s. 2): kapitalförslitningen efter den
  ekonomiska livslängden. 7 §: investering i en befintlig anläggning.
- EIFS 2015:2, de äldre föreskrifterna, 5 §: bråken för tiden efter den ekonomiska livslängden.
- Handboken 6.3, När anläggningen ursprungligen tagits i bruk (s. 30): åldersuppgiften, och att en anläggning utan
  ålder inte ger någon kapitalkostnad.
- Ei:s beslutsbilaga 6, normvärdeslistan för 2024–2027.
