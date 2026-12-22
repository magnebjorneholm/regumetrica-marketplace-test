# Kalkylräntan

Den här filen beskriver Ei:s kalkylränta för 2024–2027: var den står, formeln och parametrarna, avrundningen,
varför förordningens formel inte tillämpas, omvandlingsräntan och vad en annan ränta ändrar i resten av
beräkningen. Läs den när användaren vill pröva en annan ränta eller en annan parameter, frågar varför en
omräkning ur parametrarna inte ger exakt Ei:s tal, eller vill veta vad som rättsligt styr räntan.

## Var räntan står

Ei fastställer en real kalkylränta före skatt på 4,53 procent, en och samma för hela perioden 2024–2027 (Ei:s
beslutsbilaga 7, avsnitt 2 och tabell 5, s. 30). Det är räntan som avkastningen på kapitalbasen räknas med.
Bredvid den står den nominella kalkylräntan före skatt, 6,64 procent, som Ei använder som omvandlingsränta.

Räntan vilar på Ei:s eget beslut, och det är lätt att ta fel på varför. Ellagen anger målet: ramen ska ge en
sådan avkastning på kapitalbasen som behövs för att i konkurrens med alternativa placeringar med motsvarande risk
få tillgång till kapital för investeringar (ellagen 5 kap. 1 §). Intäktsramsförordningen föreskriver en formel
för räntan (17 § och bilaga 2, s. 7), och Ei:s formel har förordningens form. Men förordningens regler om räntan
tillämpas inte för 2024–2027. Kammarrätten i Jönköping meddelade den 16 juni 2022 domar i målen om
intäktsramarna för 2020–2023, och enligt dem får bestämmelser i nationell rätt inte tillämpas om de begränsar
Ei:s möjlighet att självständigt välja metoder och värden för kalkylräntan, eftersom de strider mot
elmarknadsdirektivet. Domarna vann laga kraft den 12 januari 2023 (bilaga 7, avsnitt 1.4, s. 8). Ei:s
föreskrifter säger ingenting om räntan. Metoden och parametrarna står därför bara i bilaga 7.

Två dokument till hör till bakgrunden och ska inte förväxlas med beslutet. Ei:s Metodbeskrivning för kalkylränta
2024–2027 från 2023 är ett utkast, alltså underlag; beslutet är bilaga 7. Parametrar för kalkylränta, elnät
2024–2027 från 2023 är en konsultrapport.

I bilaga 7 betyder jämförelseföretag de bolag som skuldandelen, tillgångsbetat och kreditriskpremien skattas på.
Det är inte de företag användaren jämför sig med.

## Formeln

Ei räknar räntan i fem led (bilaga 7, avsnitt 1.3, ekvation 3–4, s. 6). $S$ är skuldandelen, $T$
skattesatsen, $I$ inflationen, $R_F$ den riskfria räntan, $CR$ kreditriskpremien, $MRP$ aktiemarknadsriskpremien och
$\beta_A$ tillgångsbetat.

1. Aktiebeta: $\beta_E = \beta_A \left(1 + (1 - T) \frac{S}{1 - S}\right)$.
2. Kostnad för eget kapital: $R_E = R_F + \beta_E \cdot MRP$.
3. Kostnad för lånat kapital före skatt: $R_D = R_F + CR$; efter skatt $R_D (1 - T)$.
4. Nominell kalkylränta före skatt: $W_{nom} = \frac{R_D (1 - T) S + R_E (1 - S)}{1 - T}$.
5. Real kalkylränta före skatt: $W = \frac{1 + W_{nom}}{1 + I} - 1$.

Räntan är real och före skatt av ett skäl som hör till resten av regleringen: kapitalbasen värderas realt och
företagens resultat bedöms före skatt. Därför räknas den nominella räntan efter skatt om till en real ränta före
skatt (bilaga 7, avsnitt 1.11, s. 27–28).

Bilaga 7 har ett tryckfel i det femte ledet. Ekvation 3 (s. 6) har $1 - I$ i nämnaren. Ekvation 4 (s. 28) och
förordningen delar med 1 + inflationen, och bara det ger talen i tabell 5. Räkna med $1 + I$, och säg det om
användaren har räknat efter ekvation 3 och fått något annat.

## Parametrarna

Ei:s värden står i bilaga 7, tabell 5 (s. 30):

- skuldandel: 36 procent;
- tillgångsbeta: 0,37;
- riskfri ränta: 2,87 procent;
- aktiemarknadsriskpremie: 6,68 procent;
- kreditriskpremie: 1,14 procent;
- skattesats (bolagsskatt): 20,6 procent;
- inflation: 2,02 procent, medelvärdet för 2024–2032 av Konjunkturinstitutets KPIF-prognos (bilaga 7, tabell 4).

Tabell 5 har också Ei:s avrundade mellanled: nominell kostnad för eget kapital efter skatt 6,45 procent,
nominell kostnad för lånat kapital efter skatt 3,18 procent, nominell kalkylränta före skatt 6,64 procent och
real kalkylränta före skatt 4,53 procent.

## Avrundningen

Ei avrundade parametrarna och varje led till två decimaler: "Genomgående har vi avrundat parametrarna till två
decimaler" (noten till tabell 5, s. 30). Den beslutade räntan är alltså slutet på en avrundad kedja, och den som
räknar om den utan att avrunda får inte exakt samma tal:

- de fem leden räknade på de sju parametrarna, utan avrundning, ger 6,6389 procent nominellt och 4,5275 procent
  realt;
- de två sista leden räknade på tabellens kostnader för eget och lånat kapital ger 6,6408 och 4,5293 procent.

Båda vägarna avrundas till tabellens 6,64 och 4,53 procent. Skillnaden i tredje decimalen är avrundning, inte
ett räknefel hos Ei och inte en avvikelse i Regumetrica. Därför tar nuvarande reglering den beslutade räntan
4,53 procent som den står, i stället för att räkna fram den ur parametrarna.

I ett case avrundas båda räntorna på samma sätt, till två decimaler i procent, hur räntan än anges. Ett case som räknar
räntan ur Ei:s sju parametrar ger därför 4,53 procent, samma som nuvarande reglering. Ange räntan med två decimaler i
svaret; fler decimaler finns bara i mellanleden. Med andra parametrar än Ei:s kan den som avrundar varje led, som Ei
gjorde, få en ränta som skiljer sig i den sista decimalen från casets.

## Att anta en annan ränta

Räntan kan anges på tre sätt i ett case, och sättet avgör vad som går att ändra.

Direkt. Användaren anger den reala räntan före skatt, det tal kapitalkostnaden räknas med. Utan annat antagande
är det Ei:s 4,53 procent. Den nominella räntan räknas tillbaka med det femte ledet omvänt, $(1 + W)(1 + I) - 1$,
med Ei:s inflation 2,02 procent: för 4,53 procent blir det 6,6415, avrundat 6,64 procent. Inflationen går inte
att ändra på det här sättet, och inga mellanled finns att visa, eftersom en ränta inte bestämmer dem.

Ur grundparametrarna. Användaren ändrar en eller flera av de sju parametrarna, och resten behåller Ei:s värden.
De fem leden räknas i ordning utan avrundning, och mellanleden går att visa: aktiebetat, kostnaden för eget
kapital, kostnaden för lånat kapital efter skatt och de två räntorna.

Ur de härledda parametrarna. Användaren anger de fem värden tabell 5 skriver ut: den nominella kostnaden för
eget kapital efter skatt, den nominella kostnaden för lånat kapital efter skatt, skuldandelen, skattesatsen och
inflationen. Bara det fjärde och det femte ledet räknas. Ingen prövar att de två kostnaderna stämmer med några
grundparametrar, och ingen aktiebeta kommer ut.

Gränser finns bara där räkningen går sönder. Skuldandelen får inte vara 1 när räntan räknas ur
grundparametrarna, eftersom aktiebetat delar med 1 − skuldandelen. Skattesatsen får inte vara 1, eftersom den
nominella räntan före skatt delar med 1 − skattesatsen. Inflationen får inte vara −1, eftersom den reala räntan
delar med 1 + inflationen. Allt annat räknas, också en negativ ränta och en andel under 0 eller över 1: det är
användarens bedömning, och Regumetrica tar inte ställning till om den är rimlig.

Flera räntor prövas bäst som alternativ i samma case, så att de står sida vid sida; ett färdigt exempel med tre
reala räntor finns bland exempelcasen.

## Omvandlingsräntan

Omvandlingsräntan är den nominella ränta som gör om det bokförda värdet på anläggningar utanför kapitalbasen
till en löpande kostnad. Ei räknar en sådan kostnad för anläggningar som inte får ingå i kapitalbasen:
avskrivningen plus avkastning på det oavskrivna beloppet (Ei:s handbok för inrapportering inför 2024–2027, 9.4.5,
s. 73). I beräkningen är kostnaden årets avskrivning plus omvandlingsräntan gånger föregående års utgående
bokförda värde, och den hör till de påverkbara kostnaderna. Handbokens exempel: avskrivning 100 tkr och utgående
bokfört värde 1 000 tkr ger 140 tkr med exemplets påhittade ränta 4 procent.

Handboken anger inget värde; räntan "kommer att kommuniceras i Ei:s beslut om intäktsram". Värdet för 2024–2027
är 6,64 procent. Det står i Ei:s arbetsbok bland parametrarna för de påverkbara kostnaderna, samma för alla
företag, och är den nominella kalkylräntan före skatt i bilaga 7, tabell 5 (s. 30).

Här går en generalist lätt fel: omvandlingsräntan följer inte med när kalkylräntan ändras. Ei meddelade ett
fast värde för perioden, och nuvarande reglering håller det fast. Ett case kan i stället låta omvandlingsräntan
följa kalkylräntan. Då blir den casets nominella ränta före skatt, redan avrundad: med 5 procents real ränta
angiven direkt 7,12 procent, med 4 procent 6,10 procent, och med Ei:s 4,53 procent samma 6,64 procent som i dag.
Att räntan följer kalkylräntan är Regumetricas alternativ och inte Ei:s metod; säg det när du redovisar ett
sådant case.

## Vad räntan påverkar

Kalkylräntan går till kapitalkostnaden, där den ger avkastningen på kapitalbasen, och därifrån till
intäktsramen. Den når också taket för incitamentens justering av ramen, som räknas på avkastningen.

Den når inte effektiviseringskravet. Effektivitetsmätningen tar Ei:s fasta kapitalkostnad, så en annan ränta
ändrar varken effektiviteten eller kravet. Det gäller också när omvandlingsräntan följer kalkylräntan: de
påverkbara kostnader som effektivitetsmätningen räknar med är Ei:s fasta värden.

De påverkbara kostnaderna i ramen ändras bara om caset låter omvandlingsräntan följa kalkylräntan. När du
förklarar vad en annan ränta ger är huvuddelen alltså avkastningen i kapitalkostnaden, och resten är oförändrat
om användaren inte har valt något annat.
