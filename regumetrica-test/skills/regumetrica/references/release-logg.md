# Vad som är nytt i Regumetrica

Pluginets versioner med den nyaste först, skrivna för dig som använder Regumetrica. Rubriken är versionen och
datumet då den kom. Ett avsnitt börjar med det viktigaste i en mening och säger sedan vad som är nytt, ändrat och
rättat, och sist vad du behöver göra efter uppdateringen. Avsnitten före v0.5.1 är skrivna som en enda lista.
Regumetrica säger till i samtalet när det finns en nyare version än den du har installerad; hur du uppdaterar står
i handbokens kapitel om att komma igång.

## v0.8.1 (2026-12-23)

Källhänvisningarna i ett svar öppnar nu originalet på rätt sida, och pluginet installeras och uppdateras från en
marknadsplats i stället för med en fil.

### Nytt

- Källkontroll: ett påstående som bygger på ett dokument får en numrerad länk. Länken öppnar originalet i
  webbläsaren, på rätt sida, med stället markerat och påståendet ovanför, så att du kan pröva det själv. Där kan du
  också söka i dokumentet och öppna hela PDF:en. Sist i svaret står källorna i en lista, varje dokument en gång med
  hela namnet och datumet.
- Du kan välja Regumetrica med ett kommando: skriv ett snedstreck i programmet du använder och välj regumetrica eller
  e-diarium. Att skriva ordet Regumetrica i frågan fungerar som förut.

### Ändrat

- Pluginet används bara när du skriver ordet Regumetrica eller väljer kommandot. Det gäller nu också sökningen i
  Ei:s e-diarium: skriv till exempel "Regumetrica: hämta Ellevios nätutvecklingsplan ur Ei:s e-diarium". Förut räckte
  det att nämna e-diariet.
- Hämtningen av el- och energimarknadsdata till en egen mapp ingår inte längre i pluginet.
- Från och med den här versionen behöver ett sparat resultat räknas om bara när beräkningen eller underlaget har
  ändrats, inte vid varje ny version.

### Efter uppdateringen

- Har du pluginet som en uppladdad fil sedan förut: ta bort den, lägg till Regumetricas marknadsplats i programmet du
  använder och installera pluginet därifrån. Stegen står i handbokens kapitel om att komma igång. Har du redan
  installerat från marknadsplatsen behöver du inte göra något. Nya versioner kommer sedan därifrån.
- Sparade resultat räknas om en gång, när du ber om det: sättet att avgöra om ett resultat behöver räknas om
  är nytt. Inga tal i nuvarande reglering har ändrats. Dina case är kvar med sina antaganden.

## v0.7.0 (2026-12-17)

Du skapar nu ditt konto själv, och vilka företag en fråga gäller skriver du i frågan i stället för att spara på kontot.

### Nytt

- Den som saknar konto registrerar sig på inloggningssidan med sin e-postadress, en engångskod som kommer med e-post
  och ett eget lösenord. Där kan du också berätta vem du är, var du arbetar och vad du ska använda Regumetrica till. Det
  är frivilligt, och du ändrar det när du vill genom att säga det till AI:n.
- Dokument om hur Finland och Norge reglerar sina elnät, och europeiska översikter: tillsynsmyndigheternas metoder och
  skäl, konsultrapporter, domar, granskningar och branschens synpunkter. De tas med när du frågar efter andra länder, och
  svaret säger vilket land en uppgift gäller.
- Egna analyser når uppgifter om vem som äger elnätsföretagen, år för år 2020–2026: den direkta ägaren, koncernen, de
  yttersta ägarna med andel, koncernernas andra verksamheter och ägarbyten. Uppgifterna är Regumetricas sammanställning
  ur flera källor, med citat och sida för varje led. Ett år utan eget belägg är märkt som antaget oförändrat.
- Du kan söka i Ei:s e-diarium och få handlingarna i en mapp du anger: ett företags beslut, nätutvecklingsplaner,
  koncessioner. Det räcker att nämna e-diariet i frågan, till exempel "hämta Ellevios nätutvecklingsplan ur Ei:s e-diarium".
  Svaret säger när Ei inte har publicerat handlingarna i ett ärende, så att du kan begära ut dem. Filerna går direkt från
  Ei till din mapp. Säger AI:n att nätet är spärrat behöver e-diarium.ei.se tillåtas i programmet du använder.
- Fler svenska dokument och EU-dokument, bland dem Kammarrätten i Jönköpings dom 2022 om intäktsramarna 2020–2023,
  elmarknadsdirektivet och EIFS 2026:11, som upphäver dagens kvalitetsregler för tillsynsperioder från 2028.

### Ändrat

- Nämn företaget eller företagen i frågan, till exempel "Regumetrica: jämför effektiviteten hos Ellevio och E.ON".
  Skriver du "vår intäktsram" utan att ha sagt vilket företag du menar frågar AI:n, och svaret sparas inte.
- Figurerna i en egen analys ritas alltid i Statas utseende, om du inte ber om något annat. Under figuren står urvalet,
  metoden och källan, så att den går att läsa för sig.
- Svaren säger riktningen, storleken och jämförelsen i samma mening, visar formler som formler och nämner Ei:s
  datakällor med Ei:s egna namn.

### Rättat

- I dokumentens text är tappade bindestreck återinsatta, och en fotnot hör till det avsnitt som hänvisar till den. Fyra
  fotnoter som saknades i konsekvensutredningen inför 2028–2031 är tillagda.

### Efter uppdateringen

- Uppdatera pluginet för att fortsätta arbeta: versionen hör ihop med en ny version av Regumetrica på servern.
- Har du tidigare sparat ett eget företag eller företag att jämföra med på kontot används de inte längre. Dina case är
  kvar.
- Beräkningen har en ny version, så sparade resultat räknas om en gång när du ber om det. Inga tal i nuvarande reglering
  ändrades.
- En egen analys som läser rådatan om avbrotten per kund eller indikatorerna för smarta elnät kan behöva skrivas om.
  AI:n gör det när du ber den räkna om analysen.

## v0.6.0 (2026-12-16)

Regumetrica hämtar nu elmarknadsdata från källan till en mapp på din egen dator, med en beskrivning av datan bredvid.

### Nytt

- Be om en serie från ENTSO-E, Svenska kraftnät, eSett eller Nord Pool, till exempel "Regumetrica, hämta
  dagen före-priserna för SE3 2024 från ENTSO-E och lägg dem i mappen elpriser". Du får en tabell som CSV, en beskrivning
  och källans orörda svar.
- Beskrivningen säger vad en rad är, enheterna, vilka intervall som saknas, när upplösningen byter från timme till
  kvart, vad som är preliminärt och vilka villkor som gäller när du sprider datan.
- Datan går direkt från källan till din mapp. Den passerar inte Regumetricas server och sparas inte på ditt konto.
- Hämtningen finns ännu inte i alla program; AI:n säger till om den saknas i ditt.

### Efter uppdateringen

- Svenska kraftnät och eSett kräver ingen nyckel. ENTSO-E kräver en egen, gratis, som tar upp till tre arbetsdagar att
  få. Nord Pool kräver ett eget, betalt abonnemang.
- Programmet du använder kan behöva tillåta källornas adresser. Vilka de är och var det görs står i handbokens kapitel om
  att komma igång.
- Beräkningen, underlaget och dina sparade case och resultat är desamma som i v0.5.1.

## v0.5.1 (2026-12-15)

Vad som är nytt i varje version följer nu med pluginet, så att du kan fråga efter det i samtalet.

### Nytt

- Skriv "Regumetrica: vad är nytt?" så svarar AI:n med vad den version du har installerad innehåller, och på
  begäran vad som kom i de tidigare versionerna.
- När det finns en nyare version än den du har säger AI:n också att du kan fråga vad som är nytt när du har
  uppdaterat.

### Efter uppdateringen

- Du behöver inte göra något mer. Beräkningen, underlaget och dina sparade case och resultat är desamma som i
  v0.5.0.
- Kommer du från en äldre version än v0.5.0 gäller också det som står under v0.5.0.

## v0.5.0 (2026-12-14)

- Ei:s dokument söks efter vad frågan gäller och inte efter exakta ord: böjningsformer och andra namn på samma sak
  räknas med. AI:n läser ett helt avsnitt eller en sida, anger avsnitt och sida i svaret och kan hålla sig till ett
  dokument eller ett slag av dokument.
- Egna analyser når mer underlag som beskrivna tabeller: marktäcket och markens höjd per kvadratkilometer, vind,
  temperatur, nederbörd och snö ur vädermodellerna ERA5 och ERA5-Land, SMHI:s vindmätningar per station och dygn och
  blixtnedslagen 2016–2024. Rutorna och cellerna går att föra till företagens koncessionsområden.
- Ei:s koder för redovisningsenheterna går att följa 1999–2025: vilken kod som bär ett nät ett visst år, och
  kodbyten och sammanslagningar med beläggen för varje koppling.
- Kapitalbasen företagen rapporterade inför 2024–2027, följd över tid med reglerna i Ei:s förslag för 2028–2031:
  värdet, avskrivningen och avkastningsbasen per halvår. Talen är Regumetricas beräkning av ett förslag som inte är
  beslutat, och det finns inget värde från Ei att pröva dem mot.
- Figurerna ur ett analysskript ritas i Statas utseende, om skriptet inte väljer något annat.
- Underlaget har en ny version, så sparade case och resultat räknas om en gång när du ber om det. Inga tal i
  nuvarande reglering ändrades.
- En egen analys från en tidigare version som förde Ei:s koder till företagen kan behöva skrivas om, eftersom
  kopplingen mellan koderna och företagen nu är en egen tabell. AI:n gör det när du ber den räkna om analysen.
- Den här versionen hör ihop med en ny version av Regumetrica på servern; uppdatera pluginet för att fortsätta
  arbeta.

## v0.4.0 (2026-11-24)

- Egna analyser når mer statistik, som beskrivna tabeller: Ei:s årsrapporter 1998–2025, avbrottsstatistiken
  2010–2024, nätavgifterna för Ei:s typkunder, indikatorerna för smarta elnät och uppgifterna ur bilagorna till Ei:s
  rapport om utfallet av regleringen, och därtill SCB:s konsumentprisindex och byggkostnadsindex, folkmängden,
  arealen, tätorterna, bostäderna och markanvändningen per län och kommun och Energimyndighetens energistatistik
  per kommun. Varje tabell har en beskrivning av vad en rad är och vad varje kolumn betyder, och AI:n läser den
  innan den räknar.
- Ett svar som bygger på en sådan tabell säger att talen är bearbetade uppgifter ur källan: de är inte Ei:s beslut
  och inte Regumetricas beräkning.
- Kriteriet för ej jämförbara företag i effektivitetsmätningen tar kvartilerna på supereffektiviteten, som Ei
  beskriver det. Nuvarande reglering ger samma tal som förut; ett case med andra variabler eller en annan gräns kan
  få andra ej jämförbara företag.
- Underlaget har en ny version, så sparade case och resultat räknas om en gång när du ber om det; inga tal i
  nuvarande reglering ändrades av det.
- En egen analys från den förra versionen kan behöva skrivas om, eftersom tabellerna den läste har fått nya namn.
  AI:n gör det när du ber den räkna om analysen.
- Den här versionen hör ihop med en ny version av Regumetrica på servern; uppdatera pluginet för att fortsätta
  arbeta.

## v0.3.0 (2026-11-16)

- Svaren är skrivna för dig som arbetar med intäktsramsregleringen: slutsatsen först, i regleringens och
  branschens ord, med källor angivna som i en utredning (dokument, avsnitt och sida) och belopp i miljoner och
  miljarder kronor.
- Regumetrica används när du skriver Regumetrica i din fråga, och i det arbete som följer i samma samtal. Andra
  frågor om elnät besvaras som förut, utan Regumetrica.
- Samtalet börjar med din fråga. Vilket företag du arbetar med frågar AI:n efter först när svaret beror på det,
  och det sparas på ditt konto till nästa gång.
- Ett resultat visas som skillnaden mot nuvarande reglering, i kronor och i procent, för ditt företag, de företag
  du jämför med och samtliga 148 företag. Ei:s beslut nämns där det avviker från beräkningen, med orsaken.
- Egna analyser: när din fråga går utanför de antaganden som går att välja skriver AI:n egen kod, som Regumetrica
  kör. En egen metod räknar en del av beräkningen på ett annat sätt, och resten av beräkningen följer med; ett
  analysskript räknar fritt på tabellerna och underlaget och lämnar egna tabeller, texter och figurer.
- Talen ur en egen analys är dina egna, inte Ei:s eller Regumetricas, och varje svar säger det.
- Analysen sparas i caset med koden och kan räknas om med samma tal. Med en delningskod hämtar en kollega en kopia
  av caset till sitt eget konto och räknar det själv.
- Metodbeskrivningen visar också vad en egen metod ska lämna i varje del av beräkningen.
- Figurerna har ny form: intäktsramen post för post går från kostnaderna till intäktsramen i förhandsbeslutet och
  sedan incitamenten för 2024; figuren över effektiviteten har alltid effektiviseringskravet bredvid sig; kartan
  visar också intäktsramen och avkastningen per kund. Figurerna och kartan använder samma ord som svaren och visar
  belopp i mnkr.
- Ei:s dokument har fått ett till, en konsultrapport om Ei:s inriktning inför 2028–2031.
- Handboken är omskriven och kortare: åtta kapitel om vad du kan be om, hur svaren ska läsas, hur du sparar och
  delar, egna analyser, underlaget och begränsningarna.
- Underlaget fick en ny version, så äldre case och resultat räknas om en gång när du ber om det; inga räknade tal
  ändrades av det.
- Den här versionen hör ihop med en ny version av Regumetrica på servern och ersätter de tidigare; uppdatera
  pluginet för att fortsätta arbeta.

## v0.1.0 (2026-11-05)

- Första versionen: Regumetrica räknar Ei:s intäktsramar för de 148 lokalnätsföretagen 2024–2027 med dina egna
  antaganden och jämför med nuvarande reglering, genom ditt konto.
- Metodbeskrivningen: varje del av beräkningen med underlag, steg, antaganden och Ei:s källor, och koden på
  begäran.
- Ei:s föreskrifter, beslutsbilagor, lagar och rapporter, med sökning och citat med sida.
- Figurer över intäktsramen post för post, leveranskvaliteten mot normen och effektiviteten, och ett mått per
  företag på Sverigekartan.
- Handboken som PDF.
