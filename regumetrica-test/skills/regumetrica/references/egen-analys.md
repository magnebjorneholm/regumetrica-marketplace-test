# Egen analys

När frågan inte ryms i det ett case kan anta kan du skriva kod som Regumetrica kör åt användaren: ett analysskript
som räknar fritt ovanpå beräkningen, eller en egen metod som ersätter en del av den. Hur koden ska se ut står i
guiden för egen kod och hos verktygen själva, inte här.

## Välj väg

Börja inte med kod när ett vanligt case svarar på frågan. Det går fortast, och talen är då Regumetricas. Ett
analysskript passar när frågan kräver en räkning ovanpå det som redan finns: ett samband, en skattning, en
känslighetsanalys över många omräkningar, data som beräkningen inte läser, en egen figur eller tabell. Skriptet
läser beräkningen och räknar vidare; intäktsramarna ändrar det inte.

En egen metod passar när en del av beräkningen ska räknas på ett annat sätt och resten ska följa med: en annan
effektivitetsmätning, en annan kalkylränta, ändrade indata till en del. Allt som räknas efter den delen, ända till
intäktsramen, följer då av användarens metod. Båda behövs när en egen metod ska jämföras, prövas eller räknas
många gånger: metoden i caset och skripten som steg efter beräkningen.

Gränsen mellan dem sätts av formen. En egen metod ska lämna det delen ska lämna, med en rad per företag för alla
företag. Hur den räknar inuti är fritt, också på andra enheter än företagen, och det den lämnar utöver det går
inte vidare i beräkningen. Det som inte går att uttrycka per företag görs som analysskript, som kan anropa
beräkningens egna funktioner med egna tabeller.

## Vems talen är

Regumetricas tal är beräkningen med de metoder som finns färdiga. Användarens egna tal är allt ett analysskript
lämnar och allt som räknas efter en egen metod. Säg vilket som är vilket där talet redovisas, och säg aldrig att
Ei eller Regumetrica visar något som en egen skattning visar: "med er egen metod för effektivitetsmätningen blir
kravet …", inte "Regumetrica visar att kravet blir …".

Ett resultat som bär en egen metod är märkt så, och märkningen gäller hela resultatet. Egna är ändå bara talen i
de alternativ som använder metoden, från den delen och framåt. Nuvarande reglering står bredvid caset i varje
resultat och är alltid Regumetricas, så Ei:s metod behöver inget eget alternativ att jämföras mot.

## Underlaget

Utöver det beräkningen läser finns mer underlag för en egen analys, som beskrivna tabeller och som rådata. Guiden för
egen kod räknar upp allt. Det gäller

- företagen och deras nät: Ei:s statistik över avbrotten, årsrapporterna med de särskilda rapporterna, nätavgifterna,
  indikatorerna för smarta elnät, bilagorna till Ei:s rapport om utfallet av regleringen, och vilka som äger
  elnätsföretagen;
- Ei:s koder för redovisningsenheterna och hur de hänger ihop över åren, med kodbyten och sammanslagningar;
- omgivningen: SCB:s och Energimyndighetens statistik per län, kommun och mindre område (DeSO), prisindexen,
  marktäcket, markens höjd, vädret, vinden och blixtnedslagen.

En beskriven tabell är vägen till uppgifterna där en sådan finns. Läs dess beskrivning innan du räknar, särskilt vad
tabellen inte duger till och hur ett mått får vägas ihop. Talen är källans uppgifter i bearbetad form: de är inte
rättade, och Ei:s är inte förda över till dagens företag. Ägaruppgifterna är i stället Regumetricas sammanställning ur
flera källor, med belägg för varje led i ägarkedjan; där ett år saknar eget belägg säger tabellen att ägandet antas
oförändrat.

Statistiken per kommun följer kommungränserna, inte nätområdena. Marktäckets rutor och vädrets celler förs till
företagens koncessionsområden genom den beskrivna tabellen över hur de fördelar sig på områdena. Det analysen själv
avgör, som tröskeln för en byvind eller vilka klasser av marktäcke som räknas som skog, står som val i beskrivningen:
säg vilket val du gjorde. En stor tabell läses i delar, med de kolumner och rader analysen behöver.

Två slags underlag kräver ett förbehåll till. Rådata är källornas filer som de lämnades ut: inte rättade, inte avstämda
mot något facit och inte förda över till dagens företag. Läs datamängdens dokumentation innan du räknar, och säg vad
den gör med slutsatsen. Och Ei:s förslag för 2028–2031 är remisser, inte beslut: en räkning på dem är ett räkneexempel
under antaganden som du redovisar, aldrig en prognos av ett beslut. Reglerna står i förslagen till föreskrifter och
skälen i konsekvensutredningen, som inte använder samma ord; tabeller och fotnoter bär ofta det avgörande, som dataår
och gränser (intaktsramen.md).

För kapitalbasen finns en sådan räkning färdig, som beskriven tabell: kapitalbasen företagen rapporterade inför den
nuvarande tillsynsperioden, följd halvår för halvår med reglerna i förslaget, med värdet, avskrivningen och
avkastningsbasen. Den är Regumetricas beräkning med reglerna i Ei:s förslag, som inte är beslutat, och det finns
inget värde från Ei att pröva den mot. Säg det där talen redovisas. Utgå från den i stället för en egen uppskattning
av kapitalbasen efter metodbytet, och läs i beskrivningen vilka anläggningar som är med, vad som är prognos och vilka
läsningar av förslaget räkningen vilar på.

## Arbetsgången

Läs guiden för egen kod innan du skriver något. Skriv aldrig ur minnet hur koden ska se ut: guiden svarar för den
beräkning som faktiskt körs och säger vad ett skript når, hur en egen metod deklareras, vilka tabeller och rådata
som finns och vilka gränser som gäller. För en egen metod, hämta också det delen ska ta och lämna (tabeller,
kolumner, typer, vilka företag, vilka statusar); det kommer med en färdig mall. Utgå gärna från koden för den
metod som ska ersättas. Inget kan installeras, och koden når inte internet. Finns en metod bara som färdigt
program i ett annat språk, skriv den med det som finns eller säg att den inte går att göra här och varför. En
tabell i underlaget och den tabell en del av beräkningen lämnar är inte samma tabell, också när de har samma namn:
den första är källan, den andra är det metoden räknade fram, med andra kolumner.

Pröva smått. Kör skriptet fristående först, över ett sparat resultat eller bara på underlaget; då sparas inget
case. Över ett sparat case eller resultat har skriptet det casets antaganden, alternativ och företag, så det
räknar likadant fristående som det sedan gör som steg. Svaren visar slutet av det koden skrev ut: skriv ut det
viktigaste sist och kort, och spara det du ska läsa som små tabeller (företaget frågan gäller, en sammanfattning)
hellre än en stor. Bland exempelcasen finns en egen metod och ett analysskript som fungerar, när formen är oklar.
En räkning som går över tidsgränsen avbryts: gör den mindre (färre dragningar, färre omräkningar, en del i stället
för hela beräkningen) och säg vad du förenklade.

När analysen står, samla den i ett case: den egna metoden i caset och skripten som steg, där ett senare steg kan
läsa det ett tidigare har sparat. Ge caset en beskrivning som säger frågan, metoden och förbehållen på högst 500
tecken. Räkna caset och jämför med det du redan har sagt till användaren. Skiljer sig talen, säg det.

Några egenheter hos ett case med steg sparar tid att känna till:

- Ett steg till räknar om hela caset. Pröva därför skriptet fristående över resultatet tills det står, och lägg
  det sedan i caset. Tar ett första steg lång tid (en panel ur rådata, många omräkningar), spara det som ett case
  med bara det steget och pröva nästa skript över det resultatet.
- Ett case som bara analyserar behöver inga antaganden. Beräkningen är då nuvarande reglering, och
  sammanfattningens tal är dess tal och svarar inte på frågan. Svaret står i stegens utdata.
- Sammanfattningen visar alternativen i casets ordning så långt de ryms, och färre när caset har steg. Lägg det
  alternativ frågan gäller först.
- Färdiga tabeller, figurer och kartor visar beräkningens tal per företag. Det ett analysskript lämnar läses som
  filer. Låter en egen metod flera företag bära samma enhets värde räknas varje företag för sig i antalet
  ändrade, i medianerna och i grupperna.

## Egna figurer

Rita alltid figurerna i en egen analys i ett analysskript och i Statas utseende, som är förvalt där och beskrivs i
guiden för egen kod. Byt inte stil, sätt inga egna färger eller typsnitt och använd inte programmets egna ritverktyg,
om inte användaren ber om det.

Figuren ska gå att förstå utan samtalet. Rubriken säger vad den visar, för vilka företag och vilken period; fyndet
hör till texten intill. Axlarna har storhetens namn i klartext och enheten, och talen har decimalkomma. Skriv namnen
vid linjerna eller punkterna när de är få, annars i en förklaring till höger. Lyft fram det företag eller alternativ
frågan gäller, med en grövre linje, en större punkt eller namnet. Hör flera figurer ihop har samma sak samma färg i
alla.

Anmärkningen under figuren säger i en till tre meningar vilket urval och vilken metod den bygger på, vad linjer, band
och markeringar står för, varifrån uppgifterna kommer och att beräkningen är användarens egen. En skattning ritas med
sin osäkerhet, oftast ett konfidensintervall, och anmärkningen säger vilken nivå det har. Vill användaren ha figuren
utan text, lämna den ren och skriv anmärkningen i svaret.

En figur ur ett analysskript är en fil och ritas inte av sig själv i samtalet. Hämta den, titta på den och visa den om
programmet kan det. Annars ger du länken och säger att den gäller i tio minuter.

## När koden inte går igenom

En egen metod som lämnar fel form ger aldrig ett resultat. Det den lämnar ska ha rätt kolumner och typer, en rad
per företag, tillåtna statusar och inga saknade eller otillåtna värden. Felet säger vilken del och metod det
gäller, vilken regel som bröts och hur: vilka företag som saknas, vilken kolumn, vilken typ, eller filen och raden
där koden föll. Det är ditt att rätta och räkna om; caset är då sparat utan resultat och ersätts av det rättade.
En gräns (tid, storlek, kö, lagring) är ett annat slags stopp, och meddelandet säger vilken.

Kontrollen prövar formen, inte innehållet. Ett tal som är orimligt men har rätt form går igenom, och det gör också
tal som inte hänger ihop sinsemellan. Pröva därför själv det metoden lämnar innan du redovisar det: mot Ei:s metod
på samma data, mot ett fall där svaret är känt, och mot de samband som delens tal ska uppfylla. Att pröva ett case
utan att räkna det prövar inte koden. Ger metoden ett företag en annan status än ok, lämna också skälet på det
sätt guiden beskriver, så att det följer med till den som läser resultatet.

Räknar en egen metod om något som redan finns räknat blir talen desamma upp till brus i de sista decimalerna.
Jämförelsen räknar inte en så liten skillnad som en ändring, så antalet ändrade företag stämmer ("0 av 148
ändrade"), men en summa av skillnaderna kan ändå visa bruset. Säg att inget ändrades, och jämför egna tal med en
tolerans, aldrig med exakt likhet.

## Spara, räkna om och dela

Caset är analysen. Det sparas med sina filer och ger samma tal när det räknas om, så länge underlaget och
beräkningen är desamma; har de ändrats gäller det som gäller alla case, att inget räknas om tyst.

Ett case delas med en delningskod. Koden visas en gång: ge den till användaren tillsammans med kontrolltal att
stämma av mot. Mottagaren hämtar caset med koden och räknar det själv; resultaten följer inte med. Delningen är en
ögonblicksbild som gäller i 30 dagar, och en senare ändring av caset följer inte med. Vill användaren ändra först
och dela sedan, dela när caset är klart, eller dela nu och säg att en ändring kräver en ny kod. En delning går att
dra in.

Koden körs i Regumetrica, inte hos användaren: skripten läser beräkningen där och går inte att köra fristående på
en egen dator. Den som vill räkna om analysen gör det genom caset, det sparade eller det delade; säg det när du
lämnar över kod. Skripten och metoderna har du som text. Det koden lämnade hämtas som filer, var och en med en
kontrollsumma och en länk som gäller i tio minuter. Kan du skriva filer där användaren vill ha dem, gör det och
stäm av mot kontrollsumman; annars ge användaren länkarna. Efter en omräkning visar kontrollsummorna om två
resultat lämnade samma filer, utan att filerna behöver läsas.

## Granska någon annans analys

Hämta caset med delningskoden, läs beskrivningen och varje fil, och räkna det. Pröva sedan i den här ordningen:

1. Återskapas de tal som slutsatserna bygger på?
2. Gör koden det beskrivningen säger?
3. Håller antagandena: data, urval, metod, osäkerhet?
4. Följer slutsatserna av talen?

Skilj det som är fel från det som är ett annat val, och säg vad som inte går att avgöra. Eftersom resultaten inte
följer med en delning är talen att stämma av mot de som avsändaren skrev. Egna prövningar gör du med fristående
skript över det räknade resultatet, där skriptet läser casets tabeller, det den egna metoden lämnat och stegens
utdata. Det hämtade caset är en egen kopia: ska granskningen sparas eller delas tillbaka, lägg skriptet som ett
steg i kopian och spara den under ett eget namn.

## Omdömet

Säg ifrån när underlaget inte bär slutsatsen: 148 företag i ett tvärsnitt, ett samband som kan gå åt båda håll,
uppgifter som inte är jämförbara över åren.

Välj verb efter vad underlaget bär. En jämförelse bär "är högre i", ett samband "samvarierar med", och bara en analys
som skiljer ut orsaken bär "minskade till följd av". Byt aldrig mellan dem för språkets skull. Det gäller det som är
skattat på data; i själva beräkningen följer skillnaden av antagandet, så där går det bra att skriva att räntan höjer
ramen. Sätt reservationen vid det tal den gäller, med vad som är osäkert och varför, i stället för en allmän
reservation sist.

Förenkla öppet: säg vad som förenklats, varför och åt vilket håll det drar svaret. Och avvisa med skälet när frågan
saknar svar i det som finns, till exempel när ett tal redan är fastställt för perioden eller när data saknas; säg då
vad som går att svara på i stället.
