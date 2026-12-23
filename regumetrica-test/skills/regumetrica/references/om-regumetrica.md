# Om Regumetrica

Den här filen är till för frågor om Regumetrica självt: kontot och vad som sparas på det, vad ett case och ett
resultat är för användaren, delning, hur pluginet installeras och uppdateras, och vad Regumetrica inte gör. Läs
den när användaren frågar hur något fungerar, var uppgifterna finns eller varför något inte går att räkna.
Frågor om regleringen besvaras ur de andra filerna och ur dokumenten om regleringen.

## Vad användaren har framför sig

Regumetrica räknar Ei:s intäktsramar för de 148 lokalnätsföretagen 2024–2027 med användarens egna antaganden och
jämför varje resultat med nuvarande reglering. Användaren arbetar genom en AI som har pluginet installerat.
Pluginet är instruktionerna till AI:n och kopplingen till Regumetricas server; det räknar inget självt. Intäktsramarna
räknas på servern, bakom inloggning.

Det som skickas dit är det arbetet kräver: ett case med användarens antaganden, en sökning i dokumenten, ett företag,
en figur, och i en egen analys koden AI:n skriver och filerna användaren lämnar med. Adressen är
https://mcp.regumetrica.com/mcp. När användaren ber om handlingar ur Ei:s e-diarium går de anropen i stället direkt
till Ei (se nedan). I övrigt skickar pluginet inget någon annanstans.

## Kontot och vad som sparas

Användaren skapar kontot själv, första gången Regumetrica kopplas. På inloggningssidan väljer den att registrera sig,
anger sin e-postadress, skriver in engångskoden som kommer med e-post och väljer ett lösenord. Sedan följer ett
frivilligt formulär med fyra frågor: vem användaren är, arbetsgivaren, vad Regumetrica ska användas till och övrigt. Den
som har glömt lösenordet begär ett nytt på inloggningssidan, som visas när Regumetrica kopplas på nytt. Kommer mejlet
inte fram, be användaren se i skräpposten.

Svaren i formuläret sparas på kontot. Användaren ändrar eller fyller i dem senare genom att säga det i samtalet, och du
sparar det. Svaren från registreringen finns också kvar hos Auth0, som sköter inloggningen, till dess att hela kontot
raderas. Vilket lokalnätsföretag en fråga gäller, och vilka det ska jämföras med, hör inte till kontot: det skriver
användaren i frågan.

Också casen och resultaten sparas på kontot. Ett case eller ett resultat nås bara från det konto det hör till; från ett
annat konto finns det inte, vare sig det är okänt eller någon annans. Databasen och filerna kopieras till en separat
lagring, så att konton, case och resultat kan läsas tillbaka. Kontot har ett tak för hur mycket som får sparas.
Användaren kan ta bort sina case själv. En kollega installerar pluginet och skapar sitt eget konto själv, och behöver
ingens godkännande för det. Vill användaren ha hela kontot raderat vänder den sig till den som gav tillgång till
Regumetrica.

## Case och resultat

Ett case är nuvarande reglering med de antaganden användaren vill pröva, sparat under ett namn. Bara det som
antagandena når räknas om; resten är nuvarande reglering. Några saker om casen märker användaren i arbetet.

Namnet är unikt på kontot och skrivs aldrig över av ett nytt case. En variant av en tidigare fråga får därför
ett nytt namn. Ett sparat case kan däremot ändras under sitt namn, och då ligger dess äldre resultat kvar och
hör till det gamla innehållet: läs resultatet från den senaste räkningen.

Ett case rymmer upp till tio alternativ, som räknas sida vid sida. Har caset alternativ är det de som räknas;
casets gemensamma antaganden ligger under vart och ett av dem och blir ingen egen variant. Fler än tio varianter
delas på flera case.

Caset sparas innan det räknas. Går räkningen inte igenom står caset kvar på kontot utan resultat. Tas ett case
bort försvinner alla dess resultat, och dess delningar dras in.

Det finns färdiga exempelcase att utgå från, till exempel variabel skalavkastning med kundernas andel 45 procent
och tre kalkylräntor som tre alternativ. Två av exemplen är egna analyser.

Ett resultat är en räkning av ett case. Det visar upp till fyra saker bredvid varandra: caset, nuvarande
reglering, Ei:s egna tal där Ei har publicerat dem, och skillnaden mellan caset och nuvarande reglering. Där
nuvarande reglering inte träffar Ei:s tal exakt syns avvikelsen med sin orsak. Ei:s tal rättas aldrig. Ett tal
som saknas är "saknas", aldrig noll. En tabell ur ett resultat kan lämnas som CSV.

## När underlaget har fått en ny version

Ett resultat hör till beräkningen och underlaget som det räknades med, ett case till underlaget. När beräkningen eller
underlaget har ändrats sedan dess behöver resultatet räknas om; en ny version av Regumetrica ändrar inte alltid
något av dem. Inget räknas om i tysthet. Säg vad som har ändrats, och räkna om när användaren vill det: caset räknas
då med dagens underlag och får ett nytt resultat.

Säg det bara när det spelar roll, det vill säga när användaren öppnar ett äldre resultat eller ber om ett
äldre case. Talen kan bli andra efter en omräkning, men behöver inte bli det.

## Delning

Ett sparat case kan delas med en delningskod. En kollega med eget konto hämtar caset med koden och räknar det
själv; caset sparas då hos kollegan, under sitt namn eller under ett annat om namnet är upptaget där. Det här är
värt att säga till den som delar:

- delningen är en ögonblicksbild som gäller i 30 dagar, och en senare ändring av caset kräver en ny kod;
- koden visas en gång och går inte att hämta igen;
- resultaten följer inte med, bara caset med sina filer, egna metoder och analysskript;
- den som har delat kan se vilka delningar som gäller och återkalla en;
- efter tio felaktiga koder får ett konto vänta innan det kan försöka igen.

En delningskod ger alltså inte tillgång till någon annans konto. Den ger en kopia av ett case.

## Egna analyser

När frågan går utanför de färdiga antagandena skriver AI:n egen kod åt användaren: en egen metod för en del av
beräkningen, eller ett analysskript som räknar fritt ovanpå den. Talen ur en sådan analys är användarens egna,
varken Ei:s eller Regumetricas. Koden körs hos Regumetrica i en avskild miljö utan nät, som varken når databasen
eller andra kontons filer, och aldrig på användarens dator. En räkning som tar tid får användaren vänta på; den
har en tidsgräns. Analysen sparas i caset med koden och kan räknas om och delas. Tabeller, figurer och koden kan
lämnas som filer, med en länk per fil som gäller i tio minuter. Arbetsgången står i egen-analys.md.

## Söka och hämta i Ei:s e-diarium

Användaren kan be om ärenden och handlingar ur Ei:s e-diarium: ett företags beslut om intäktsram, nätutvecklingsplaner,
koncessioner, överklaganden. Filerna läggs i en mapp den anger, med en lista över dem. Det sköts av skillen e-diarium, som ännu
inte finns i alla program. Filerna går direkt från Ei till mappen: de passerar inte Regumetricas server och ingår inte
i dokumenten som är sökbara här. I många ärenden har Ei inte publicerat någon handling; den begärs då ut hos Ei:s
registratur.

## Figurer och kartan

Regumetrica har fem figurer: intäktsramen post för post för ett företag, leveranskvaliteten mot normen per
företag och kundtyp för 2024, effektiviteten och effektiviseringskravet per företag, effektiviteten i caset mot
nuvarande reglering, och ett mått per företag på Sverigekartan. Kartan har tre färdiga mått: effektiviteten,
intäktsramen per kund och avkastningen per kund, de två sista i kronor per kund och år. Figuren över
effektiviteten i caset mot nuvarande reglering finns bara när caset ändrar någon effektivitet.

Figurerna visar caset, med nuvarande reglering att läsa av i figuren; Ei:s egna tal ritas inte. Fem företag saknar
område på kartan, bland dem Sörbylunds Elnät HB. De syns inte på kartan men har sina värden i tabellerna. Där
två företags områden överlappar visas det ena.

Figuren ritas av programmet användaren sitter i. Ett program som inte ritar figurer får samma tal som en tabell
i text.

## Dokumenten om regleringen

Regumetrica håller dokumenten om regleringen sökbara: lagar och förordningar, Ei:s föreskrifter, beslutsbilagor,
remisser, promemorior, rapporter och handböcker, och andras rapporter, bland dem konsultrapporter. Varje dokument
säger självt vad det är: slaget, ställningen (beslutat, förslag eller underlag, och för en författning när den
gäller) och vad det används till. Fyra saker om samlingen går inte att gissa.

Allt finns inte som text. Några källor är data och inte text; samlingen säger vilka. Det beräkningen hämtar ur dem
syns i resultatens tabeller. En egen analys når fler år av dem genom guiden för egen kod, där en del av Ei:s, SCB:s
och Energimyndighetens statistik finns som beskrivna tabeller (egen-analys.md).

Sidan i en hänvisning är sidan i PDF:en. I några äldre dokument finns bara den tryckta sidan, och numren kan då
skilja sig; texten säger vilken sida den bär, och du säger vilken du anger.

Samlingen har också dokument om andra länder: tillsynsmyndigheternas metoder och skäl, konsulternas underlag, domar,
granskningar och branschens synpunkter i Finland och Norge, och europeiska översikter. De är till för att se hur andra har
löst samma frågor. En vanlig sökning gäller Sverige och EU och säger bara hur mycket som finns om de andra; de läses när
landet anges. Texterna står på sitt eget språk, och inget i dem gäller i Sverige. Några av dem är konsulters och
forskares verk med egna villkor: citera kort och med källa.

Samlingen är avgränsad. En sökning säger hur mycket den träffade och vilka sökord som inte står någonstans. Står
något inte i dokumenten, säg det i stället för att gissa vad Ei menar.

## Källkontrollen

Texten du läser är en bearbetning av dokumentet, och originalet är dokumentet som det gavs ut. Källkontrollen låter
användaren pröva ett påstående mot originalet: länken öppnar originalet i webbläsaren, på rätt sida, med stället
markerat och påståendet ur svaret ovanför. Den visar var uppgiften står och avgör inte om påståendet är rätt.

Lämna svarets hänvisningar för källkontroll när svaret är färdigt i sak, alla på en gång och i den ordning de numreras.
En hänvisning är påståendet som det står i svaret och ställena det bygger på, vart och ett med dokumentet, sidan och
citat ur det du läste. Ett citat är ordagrant: en mening eller en del av en mening som den står, utan fotnoternas
siffror, och ur en tabell talen ett och ett eller hela raden. Skriv inte om, korta inte mitt i och rätta inget. Stället
kan också få sitt namn: tabellen, avsnittet eller paragrafen. Flera påståenden som bygger på samma ställe kan vara en
hänvisning, med ett nummer som återkommer i svaret.

Källkontrollen görs helt eller inte alls. Står ett citat inte i texten sparas ingenting, och svaret säger vilket citat
det var och vad texten har: citera det i stället och lämna alla hänvisningar igen.

Numren och listan Källor kommer färdiga tillbaka. Sätt numret efter påståendet och listan sist i svaret, som de står,
med länkarna. I löptexten står bara numret, aldrig dokumentets namn som källa. I listan står varje dokument en gång med
hela namnet och datumet, också när det är långt, och under det ställena med sina nummer. Numren kan därför stå i en
annan ordning än i svaret. Sist står länken till hela källkontrollen.
Dokument-id:n hör aldrig hemma i svaret.

För varje citat säger källkontrollen hur det gick i originalet. Står det där är inget mer att säga. Har originalet en
liknande text som skiljer sig säger källkontrollen vad originalet har, och då gäller originalet: skriv påståendet
efter det, och säg i svaret att uppgiften i den bearbetade texten avviker och vad den säger. Citatet är ändå textens,
också när texten är fel: länken visar då avvikelsen mot originalet. Ändras svaret av det, lämna hänvisningarna igen
med påståendena som de nu står.
Går originalet inte att söka i, för att det är inskannat eller inte finns som PDF, öppnar länken sidan utan markering
eller visar bara citatet, och det behöver inte sägas.

Länken gäller i ett år och öppnas utan inloggning av den som har den. Påståendena och citaten sparas på användarens
konto under den tiden; säg det om användaren frågar vad som sparas.

## Installation

Pluginet är instruktionerna till AI:n och kopplingen till Regumetricas server. Det finns en särskild
installation för vart och ett av de program det stöder, med samma instruktioner. Vilka programmen är, kraven
för dem och installationen står i handbokens kapitel om att komma igång. En ny installation kan behöva prövas
innan den ges till användare; den som ger tillgång vet vilka som är färdigprövade.

- Du behöver ett konto hos Regumetrica, som du skapar själv när du loggar in första gången. Programmens övriga krav
  skiljer sig; se handboken.
- Pluginet installeras från Regumetricas marknadsplats, som läggs till en gång i programmet. Marknadsplatsen är
  magnebjorneholm/regumetrica-marketplace på GitHub, https://github.com/magnebjorneholm/regumetrica-marketplace.
  Stegen för programmet står i handboken.
- Efter installationen kopplar du Regumetrica och registrerar dig eller loggar in. Utan kopplingen har AI:n
  instruktionerna men inga verktyg; fungerar inget efter installationen, se efter det först.
- Varje användare kopplar sitt eget konto. Samma konto hos Regumetrica når samma sparade case från de olika
  programmen. Du kan behöva starta en ny chatt eller uppgift efter installation eller uppdatering.

## Uppdatering

Regumetrica säger till när det finns en nyare version av pluginet än den som är installerad, och det nämns en gång i
samtalet, med en hänvisning till handboken. Uppdateringen kommer från marknadsplatsen: av sig själv när programmet
är inställt på det, annars när användaren ber programmet uppdatera. Kopplingen till kontot står kvar, och en ny chatt
läser den nya versionen. Stegen för programmet står i handbokens kapitel om att komma igång. Vad en nyare version
innehåller står i dess egen release-logg och går att fråga efter först när den är installerad.

Vad som är nytt i varje version står i release-loggen, som följer med pluginet och är skriven för användaren: den
nyaste versionen först, med vad som är nytt, ändrat och rättat och vad användaren behöver göra efter uppdateringen.
Användaren kan fråga efter det i samtalet.
Handboken är en PDF, regumetrica-handbok.pdf, som ligger på marknadsplatsens sida på GitHub (adressen står under
Installation).

## Vad Regumetrica inte gör

Regumetrica gör inga prognoser. Det räknar perioden 2024–2027 med de uppgifter Ei använde, för de 148
lokalnätsföretagen.

Nästa tillsynsperiod finns bara som bakgrund. Ei:s remisser inför 2028–2031 finns bland dokumenten, men inget i
dem räknas som beslutat. En räkning på ett förslag görs som en egen analys och är ett räkneexempel under
redovisade antaganden, aldrig en prognos.

Ei:s tal rättas inte. Där Regumetrica räknar annorlunda än Ei står det som en avvikelse med sin orsak.

En egen kapitalbas går inte att lämna in än; det kommer i en senare version. Säg det när användaren vill räkna
med sin egen kapitalbas, och föreslå det som går: att skala normvärdena, att ändra livslängderna per
anläggningskategori eller att ändra kalkylräntan. Egna data som en egen analys räknar på kan däremot följa med
caset som en fil.

Incitamenten har inget värde för hela perioden. Ei:s underlag saknar år som de behöver, så utfall finns bara för
2024; periodens summa saknas och skrivs aldrig som noll (se intaktsramen.md och incitament.md).

Regumetrica bedömer inte om ett antagande är rimligt. Gränser finns bara där räkningen går sönder, aldrig för
att ett värde är osannolikt. En andel anges som ett tal mellan 0 och 1, så 45 procent är 0,45; ett värde som 7
eller 1,7 tas ändå emot och räknas. Ser ett värde ut att vara skrivet i procent, fråga vad användaren menade
innan du räknar.
