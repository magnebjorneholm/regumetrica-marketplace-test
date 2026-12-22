# Regumetrica – pluginet

Vad pluginet är, vad det skickar vart och hur det installeras

Regumetrica räknar Energimarknadsinspektionens (Ei) intäktsramar för de 148 lokalnätsföretagen under
tillsynsperioden 2024–2027 med dina egna antaganden och visar varje resultat mot nuvarande reglering: kalkylränta,
effektiviseringskrav, effektivitetsmätning, kapitalkostnad och incitament. Det håller också Ei:s beslut, föreskrifter
och remisser sökbara, med avsnitt och sida. Pluginet är för analytiker på elnätsföretag, myndigheter och
konsultbyråer. Det består av två skillar, en handbok och en anslutning till Regumetricas server, där beräkningen görs. Den
ena skillen är vad AI:n behöver veta för att svara som en sakkunnig inom intäktsramsregleringen. Den andra söker i Ei:s
e-diarium och hämtar de publicerade handlingarna till en mapp du anger.

Pluginet används bara när du ber om det: när du skriver ordet Regumetrica i din fråga eller fortsätter ett sådant
arbete i samma samtal, eller när du väljer ett av dess kommandon. Annars svarar AI:n som den brukar, också när frågan
gäller elnät, intäktsramar eller Ei.

## Vad pluginet skickar vart

Pluginet räknar ingenting själv. När AI:n använder Regumetrica skickar programmet du använder verktygsanropen (ett case
med dina antaganden, en sökning i Ei:s dokument, ett företag, en figur, och i en egen analys koden AI:n skriver och
filerna du lämnar med) till Regumetricas server `https://mcp.regumetrica.com/mcp`. Servern kräver ett konto: du
registrerar dig själv första gången, och dina case och resultat sparas på ditt konto.

När du söker i Ei:s e-diarium kör programmet du använder ett skript som följer med pluginet. Det anropar bara
`e-diarium.ei.se`, med det du söker på, och inget av det passerar Regumetricas server. Pluginet skickar inget annat någonstans.

## Installera

Pluginet installeras från den här marknadsplatsen, i Claude-appen på datorn och i Claude Code i VS Code. Du behöver en
betald plan hos Claude och ett konto hos Regumetrica, som du skapar själv första gången du loggar in.

**Claude-appen.** Öppna Customize > Plugins > Add > Add marketplace och ange `magnebjorneholm/regumetrica-marketplace`.
Installera sedan Regumetrica därifrån, öppna pluginets flik Connectors och koppla Regumetrica. Slå på Sync
automatically för marknadsplatsen, så kommer nya versioner av sig själva.

**Claude Code i VS Code.** Skriv `/plugins`, öppna fliken Marketplaces och ange adressen
`https://github.com/magnebjorneholm/regumetrica-marketplace`, eller skriv i en session:

```
/plugin marketplace add https://github.com/magnebjorneholm/regumetrica-marketplace
/plugin install regumetrica@regumetrica-marketplace
```

Logga in med `/mcp`. Automatisk uppdatering är avstängd från början för en marknadsplats som inte är Anthropics: slå
på den i `/plugin` under Marketplaces. Ett plugin du har lagt till i Claude-appen följer också med till Claude Code
genom ditt konto.

Stegen, och vad varje program kräver, står i handbokens kapitel om att komma igång.

## Kommandon

Skriv `/` och välj `regumetrica:regumetrica` för att räkna och läsa Ei:s dokument, eller `regumetrica:e-diarium` för
att söka i Ei:s e-diarium och hämta handlingar. Det räcker lika bra att skriva ordet Regumetrica i frågan.

## Läs mer

- Handboken: [regumetrica-handbok.pdf](https://github.com/magnebjorneholm/regumetrica-marketplace/blob/main/regumetrica-handbok.pdf).
- Vad som är nytt i varje version: skriv "Regumetrica: vad är nytt?" i samtalet. Svaret kommer ur release-loggen,
  som följer med pluginet.

Alla rättigheter förbehållna tills en licens är vald.
