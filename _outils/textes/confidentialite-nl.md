# Privacybeleid van Stenen & Centen

Van kracht vanaf 3 december 2026. Vorige versie: 2 december 2026.

Dit beleid legt uit wat de app Stenen & Centen met je gegevens doet, op iPhone, iPad en Android. Afhankelijk van de taal kan de app een andere naam hebben: MaConstruction (Frans), Costitecture (Engels), CuentaObra (Spaans), Obraçamento (Portugees), Ziegeld (Duits), ContoCantiere (Italiaans), Stenen & Centen (Nederlands). Dit beleid geldt voor alle versies ervan.

## Samengevat

- **Geen account nodig. Geen advertenties. Geen advertentietrackers.** Wij verkopen geen gegevens.
- **Je bouwprojecten blijven bij jou**: op je telefoon, en in je eigen iCloud- of Google-back-up. Wij hebben er geen toegang toe.
- **Delen met je partner**: een end-to-end versleutelde kopie gaat via onze server. Wij noch de hostingprovider kunnen die lezen.
- **Anonieme statistieken staan standaard uit.** De app stelt je één vraag. De statistieken worden alleen verstuurd als je ‘Delen’ antwoordt.
- **Facturen worden op de telefoon uitgelezen**: er wordt geen enkele afbeelding naar een externe dienst gestuurd om te worden uitgelezen.
- **Geen advertenties, geen tracking.**
- **Aankopen worden afgehandeld door Apple of Google.** Wij zien je naam en je betaalmiddel niet.

## 1. Wie verantwoordelijk is voor je gegevens

**Verwerkingsverantwoordelijke**
- Yamin Alouache, eenmanszaak.
- Adres: 9B rue Antoine Durafour, 42420 Lorette, France.
- E-mail: discount421@outlook.fr.

**Verantwoordelijke voor de bescherming van persoonlijke informatie** (Quebec en Canada)
- Deze functie wordt aangeduid met haar titel: ‘Verantwoordelijke voor de bescherming van persoonlijke informatie’.
- Contact: discount421@outlook.fr of 9B rue Antoine Durafour, 42420 Lorette, France.

**Vertegenwoordigers**
- Europese Unie: de uitgever is gevestigd in Frankrijk. Er is geen vertegenwoordiger nodig.
- Zwitserland: er is geen vertegenwoordiger aangewezen. De Zwitserse wet vereist dat in ons geval niet.
- Verenigd Koninkrijk: versie 2.0 wordt daar voorlopig niet aangeboden. De kwestie van een vertegenwoordiger wordt geregeld vóór een eventuele lancering in het Verenigd Koninkrijk.
- Australië en Nieuw-Zeeland: er is geen vertegenwoordiger vereist.
- Verenigde Arabische Emiraten en Qatar: er is geen vertegenwoordiger aangewezen.

## 2. Onze principes

- Wij verzamelen zo weinig mogelijk gegevens.
- Wij lezen nooit de inhoud van je bouwprojecten.
- Geen account. De app maakt geen telefoon- of gebruikers-ID aan en gebruikt geen advertentie-ID. Op Android hebben de diagnosegegevens van de bibliotheken van Google een eigen ID, beschreven in § 3.5.
- Geen advertenties, geen profiel, geen doorverkoop, geen tracking van de ene app naar de andere.
- Er wordt geen enkele geautomatiseerde beslissing over je genomen.

## 3. Wat de app doet, verwerking per verwerking

### 3.1 Wat je invoert, blijft op je telefoon

**Betrokken gegevens.** Projecten, posten, budget, uitgaven, creditnota’s, termijnen, offertes, facturen, foto’s, documenten, vakmensen en hun contactgegevens, aankooplijst (artikelen, genoteerde prijzen, artikelnummers, links, verzendkosten), land en valuta van het bouwproject.

- Alles wordt in de app opgeslagen, op je apparaat.
- Wij ontvangen daar niets van.
- De gegevens blijven bewaard zolang je ze niet verwijdert: verwijder een project, of verwijder de app.

Als je de contactgegevens van een vakman invoert, blijven die ook op je telefoon. Ze worden nooit naar ons gestuurd.

### 3.2 Back-up in je iCloud of je Google-account

**iPhone en iPad.** Als iCloud is ingeschakeld, worden je gegevens, inclusief facturen en offertes, gesynchroniseerd met je persoonlijke iCloud, bij Apple. Alleen je Apple Account heeft er toegang toe.

**Android.**
- De back-up van de telefoon (Google) kan de database en de instellingen van de app bewaren, zonder bijlagen (foto’s en bestanden van facturen en offertes). Dat gebeurt alleen als de telefoon zijn back-ups versleutelt, dat wil zeggen als hij een schermvergrendeling heeft.
- Als je die inschakelt, schrijft de automatische back-up een volledige kopie (een ZIP-bestand, met bijlagen) hoogstens één keer per dag naar je Google Drive of naar de plek die je kiest. Alleen je account heeft er toegang toe.

**Handmatige back-up (gratis).** Eén bestand bevat alles. Het wordt opgeslagen op de plek die jij kiest.

**Wie is verantwoordelijk?** Deze back-ups worden gemaakt op je eigen account, volgens je instellingen. Apple en Google beheren ze volgens hun eigen beleid. Wij hebben er geen toegang toe.

**Bewaartermijn.** Zolang jij ze bewaart. Je verwijdert ze via de instellingen van je Apple- of Google-account.

### 3.3 Delen met je partner (Stenen & Centen Plus)

**Waarvoor het dient.** Samen een bouwproject volgen, op iPhone en Android, zonder account. Uitnodigen vereist Stenen & Centen Plus; meedoen is gratis.

**Hoe het je gegevens beschermt.**
- De uitnodiging maakt op je telefoon een willekeurige geheime sleutel aan (256 bits).
- Deze sleutel reist alleen mee in de QR-code of de link die je aan je partner laat zien. Hij staat achter het teken ‘#’, dat browsers nooit naar een server sturen.
- Iedereen die deze QR-code of link heeft, kan meedoen aan het bouwproject. Laat hem alleen zien aan de persoon die je kiest.
- Het bouwproject en de bestanden ervan worden vóór het versturen op de telefoon versleuteld (AES-256-GCM, met sleutels afgeleid via HKDF-SHA256). Wij noch de hostingprovider kunnen ze lezen.
- De synchronisatie gebeurt wanneer de app geopend is.

**Wat via de server gaat.**
- De versleutelde toestand van het bouwproject, die elke telefoon daar neerzet.
- De versleutelde facturen, offertes en foto’s die de andere telefoon opvraagt.
- De vingerafdruk (hash) van het toegangstoken voor het delen. De server bewaart nooit het token zelf, en ook niet de sleutel.

**Wat de server ziet.**
- Een deelnummer en een apparaatnummer, willekeurig gekozen.
- De ID van de uitgewisselde documenten, de grootte van de gegevens en de data van uitwisseling.
- Het IP-adres, in de technische logbestanden van de hostingprovider.

De server ziet geen enkele naam, geen enkel bedrag, geen enkele leverancier, geen enkele leesbare factuur.

**Rechtsgrond.** De uitvoering van de dienst die je vraagt (artikel 6.1.b van de AVG).

**Bewaartermijnen.**

| Gegeven | Termijn |
|---|---|
| Versleuteld bestand (factuur, offerte, foto) | gewist zodra de andere telefoon het heeft ontvangen, en uiterlijk na 30 dagen |
| Versleutelde toestand van het bouwproject | zolang het delen wordt gebruikt; uiterlijk gewist na 13 maanden zonder enig bezoek |
| IP-adres in de logbestanden van de hostingprovider | 1 dag |

**Stoppen.** Meer › ‘Stoppen met delen op deze telefoon’ wist de kopie van deze telefoon van de server. Als er geen enkele telefoon meer deelneemt, verdwijnt het gedeelde bouwproject. Je bouwproject blijft op je telefoon.

### 3.4 Anonieme gebruiksstatistieken

**Standaard uitgeschakeld.** In het begin stelt de app één vraag, ‘Anonieme statistieken’, met twee even belangrijke antwoorden: ‘Delen’ en ‘Niet delen’.
- Een nieuwe gebruiker krijgt de vraag nadat hij zijn eerste bouwproject heeft aangemaakt.
- Zolang je niet ‘Delen’ hebt geantwoord, wordt er niets geteld of verstuurd.
- Als je al een eerdere versie gebruikte, krijg je de vraag bij de eerste start van versie 2.0. Vóór je antwoord wordt er niets verstuurd. Als je de statistieken al had uitgeschakeld, blijven ze uit en wordt de vraag niet opnieuw gesteld.
- Je kunt op elk moment kosteloos van gedachten veranderen: Meer › Privacy › Anonieme statistieken.

**Waarvoor ze dienen.** Weten hoeveel mensen de app gebruiken, hoe vaak, en welke functies het meest worden gebruikt, om de app te verbeteren. Niets anders.

**Wat er wordt verstuurd** naar de server van Supabase (Frankfurt), als je ‘Delen’ hebt geantwoord, in de vorm van een kleine samenvatting bij elk gebruik:
- het type telefoon (iPhone of Android), de versie van de app en de regio die op de telefoon is ingesteld (bijvoorbeeld ‘FR’), nooit je locatie;
- de dag; of het om de eerste keer openen of het eerste gebruik van de dag gaat;
- het aantal dagen sinds het vorige gebruik en sinds de installatie (geteld over maximaal 13 maanden);
- de tijd die in de app is doorgebracht;
- de gebruikte formule: gratis, Plus per maand, Plus per jaar of Plus levenslang;
- tellers uit een gesloten lijst, bijvoorbeeld ‘bouwproject aangemaakt’, ‘uitgave toegevoegd’, ‘creditnota toegevoegd’, ‘artikel op aankooplijst toegevoegd’, ‘genoteerde prijs toegevoegd’, ‘vergelijkingsofferte gekozen’, ‘PDF-rapport’, ‘delen ingeschakeld’, ‘Plus-aanbod bekeken’, ‘Plus-aankoop’.

**Wat nooit wordt verstuurd.** Geen enkel bedrag of budget. Geen enkele factuur, offerte of foto. Geen enkele naam van een bouwproject, post, vakman, artikel of leverancier. Geen enkel artikelnummer, geen enkele link, geen enkel adres, geen enkel contactgegeven. Geen enkele ingevoerde tekst. Geen enkele telefoon- of gebruikers-ID.

Elke samenvatting draagt alleen een willekeurig nummer dat speciaal voor die samenvatting is gekozen. Dit nummer dient om dezelfde samenvatting niet twee keer te tellen als de verbinding wegvalt.

**Wat wordt bewaard.** Bij ontvangst wordt de samenvatting opgeteld bij totalen per dag (bijvoorbeeld ‘12 PDF-rapporten op 3 maart op iPhone’) en daarna vergeten. Er wordt geen enkele regel per telefoon of per persoon bewaard.

**Rechtsgrond.** Je toestemming (artikel 6.1.a van de AVG en de regels over toegang tot informatie op de telefoon). Je kunt die op elk moment intrekken. Het intrekken doet niets af aan de verzendingen die al zijn gedaan.

**Bewaartermijnen.**

| Gegeven | Waar | Termijn |
|---|---|---|
| Samenvattingen die wachten op verzending (zonder verbinding) | op de telefoon | maximaal 30 dagen, maximaal 100 samenvattingen |
| Installatiedatum en datum van het laatste gebruik | op de telefoon | maximaal 13 maanden |
| Ontvangen samenvatting | server | meteen opgeteld bij de totalen, daarna vergeten |
| Nummers tegen dubbeltelling | server | 40 dagen |
| Totalen per dag | server | 25 maanden |
| IP-adres in de logbestanden van de hostingprovider | server | 1 dag |

Als je de statistieken uitschakelt, wordt alles wat er op de telefoon voor werd gebruikt, gewist.

### 3.5 Camera en het uitlezen van facturen

- De camera wordt alleen op jouw verzoek gebruikt, om je facturen en offertes te fotograferen of te scannen, en om de QR-code van de uitnodiging van je partner te lezen.
- Het automatisch uitlezen (bedrag, datum, leverancier) gebeurt op de telefoon. Er wordt geen enkele afbeelding naar een externe dienst gestuurd om te worden uitgelezen.
- **Op iPhone en iPad** gebruikt het uitlezen de ingebouwde functies van Apple (Vision, PDFKit). Er wordt niets verstuurd.
- **Op Android** is de tekstherkenning van ML Kit in de app ingebouwd. De documentscanner en de QR-codelezer komen uit de Google Play-services. Deze bibliotheken van Google sturen versleuteld technische diagnose-informatie naar Google: model en versie van de telefoon, versie van de app, prestaties (verwerkingstijd), foutcodes en een ID die eigen is aan elke installatie. Ze sturen je facturen niet, en evenmin de gelezen teksten of je contactgegevens. Google verwerkt deze informatie volgens zijn eigen regels.

### 3.6 Herinneringen

De herinneringen voor betalingen en leveringen (Stenen & Centen Plus) zijn meldingen die op je telefoon worden ingepland. Ze gaan niet via een server. De telefoon vraagt je eerst toestemming om meldingen te tonen.

### 3.7 Links in de aankooplijst

- Een link die in de aankooplijst is opgeslagen, opent in je browser, alleen als je erop tikt.
- De bezochte website ziet je bezoek zoals elk ander bezoek. Het eigen privacybeleid van die website is van toepassing.
- Wij ontvangen niets. De app voegt geen trackingcode aan de link toe.

### 3.8 Aankopen van Stenen & Centen Plus

- Aankopen worden verwerkt door de App Store (Apple) of Google Play, volgens hun eigen voorwaarden. Zij treden op als verwerkingsverantwoordelijke voor deze gegevens.
- De app controleert op de telefoon, bij de winkel, of Plus actief is.
- Wij ontvangen je naam, je contactgegevens en je betaalmiddel niet. Wij zien alleen verkooptotalen die Apple en Google aanleveren.

### 3.9 Uitnodigingspagina en website

- De uitnodigingspagina en de website van de app bevatten geen cookies, geen statistieken en geen externe scripts. De uitnodigingspagina verstuurt niets: de sleutel blijft achter de ‘#’.
- Zoals bij elke website ziet de hostingprovider van de website het IP-adres van de bezoekers in zijn technische logbestanden.
- Hostingprovider van de website: GitHub Pages, een dienst van GitHub, Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, Verenigde Staten.

### 3.10 Als je ons schrijft

- **Gegevens.** Je e-mailadres, je bericht, en wat je ervoor kiest mee te sturen.
- **Doel.** Je antwoorden.
- **Rechtsgrond.** Ons gerechtvaardigd belang om vragen te beantwoorden (artikel 6.1.f van de AVG), of de uitvoering van de overeenkomst als je over je aankoop schrijft.
- **Bewaartermijn.** Hoogstens 2 jaar en 3 maanden na het laatste contact. Wij ruimen zelf één keer per kwartaal op: gesprekken waarvan het laatste bericht ouder is dan 2 jaar, worden dan gewist, ook uit de map met verwijderde items. Er is geen automatische verwijdering.
- **E-mailprovider.** Microsoft (dienst Outlook.com), die de e-mails ontvangt die naar het hulpadres worden gestuurd.

Tip: stuur geen facturen of persoonsgegevens mee die niet nodig zijn voor je vraag.

### 3.11 Statistieken van de winkels

Apple en Google kunnen de ontwikkelaar algemene, anonieme cijfers leveren: aantal downloads, landen, crashrapporten. Dat hangt af van de deelinstellingen van je telefoon. Je kunt die wijzigen in de privacyinstellingen van je telefoon.

### 3.12 Verzoek om een beoordeling

De app kan je vragen haar te beoordelen, via het officiële systeem van de App Store (Apple) of Google Play. Je score en je recensie worden door de winkel verwerkt, volgens zijn eigen regels. De app ontvangt ze niet.

## 4. Overzichtstabel

| Verwerking | Gegevens | Rechtsgrond | Bewaartermijn | Wie heeft toegang |
|---|---|---|---|---|
| Gebruik van de app | wat je invoert | — (blijft op je telefoon) | tot verwijdering | alleen jij |
| iCloud- of Google-back-up | kopie van je gegevens | — (je eigen account) | volgens je instellingen | je Apple- of Google-account |
| Delen met je partner | versleutelde gegevens, willekeurige nummers, IP-adres | overeenkomst (6.1.b) | zie § 3.3 | je partner; Supabase (zonder te kunnen lezen) |
| Anonieme statistieken | gebruikssamenvatting, IP-adres | toestemming (6.1.a) | zie § 3.4 | de uitgever; Supabase |
| ML Kit-diagnose (Android) | technische informatie | gerechtvaardigd belang (6.1.f) | volgens Google | Google |
| Plus-aankopen | aankoopgegevens | overeenkomst, bij Apple of Google | volgens Apple of Google | Apple of Google |
| Berichten aan de hulpdienst | e-mail, bericht | gerechtvaardigd belang (6.1.f) | hoogstens 2 jaar en 3 maanden na het laatste contact (handmatige controle elk kwartaal) | de uitgever; e-mailprovider |

## 5. Dienstverleners en ontvangers

| Dienstverlener | Rol | Locatie |
|---|---|---|
| Supabase Pte. Ltd (Singapore) | verwerker: hosting van de server voor delen en statistieken | Europese Unie (Frankfurt, Duitsland) |
| Apple | winkel, betalingen, iCloud; verwerkingsverantwoordelijke voor de eigen verwerkingen | volgens Apple |
| Google | winkel, betalingen, Google-back-up, ML Kit; verwerkingsverantwoordelijke voor de eigen verwerkingen | volgens Google |
| GitHub, Inc. (GitHub Pages) | hosting van de website en de uitnodigingspagina | Verenigde Staten |
| Microsoft (Outlook.com) | ontvangst van e-mails aan de hulpdienst | volgens Microsoft |

- Supabase maakt gebruik van eigen technische dienstverleners, bijvoorbeeld voor de infrastructuur en de beveiliging van het netwerk. Daarvoor gelden de afspraken uit de verwerkersovereenkomst van Supabase.
- Wij geven je gegevens aan niemand anders door, tenzij de wet ons daartoe verplicht.

## 6. Gegevens die buiten je land worden verwerkt

- De gegevens op de server worden opgeslagen in de Europese Unie.
- Supabase Pte. Ltd is een bedrijf gevestigd in Singapore, buiten de Europese Unie. Toegang van buiten de Europese Unie blijft mogelijk, bijvoorbeeld voor technische ondersteuning. Daarvoor gelden de standaardcontractbepalingen van de Europese Commissie, die in de overeenkomst met Supabase zijn opgenomen.
- Voor het Verenigd Koninkrijk en Zwitserland gelden deze bepalingen met de aanvullingen die hun wetgeving voorschrijft.
- De website wordt door GitHub in de Verenigde Staten gehost (§ 3.9). E-mails aan de hulpdienst worden door Microsoft ontvangen (§ 3.10).
- **Canada en Quebec**: je persoonlijke informatie kan buiten Canada en buiten Quebec worden verwerkt, met name in de Europese Unie en de Verenigde Staten. Ze blijft beschermd door de maatregelen die hier worden beschreven.
- **Australië en Nieuw-Zeeland**: je persoonlijke informatie kan buiten je land worden verwerkt, met name in de Europese Unie en de Verenigde Staten. Ze blijft beschermd door de maatregelen die hier worden beschreven.
- **Verenigde Arabische Emiraten en Qatar**: je persoonsgegevens kunnen buiten je land worden verwerkt, met name in de Europese Unie en de Verenigde Staten. Ze blijven beschermd door de maatregelen die hier worden beschreven.

## 7. Beveiliging

- Alle verbindingen zijn versleuteld (HTTPS).
- Delen met je partner is end-to-end versleuteld (sleutel van 256 bits, AES-256-GCM, sleutels afgeleid via HKDF-SHA256). De sleutel wordt nooit naar de server gestuurd; die bewaart alleen de vingerafdruk van het toegangstoken.
- Op de telefoon wordt de deelsleutel bewaard in de sleutelhanger van de iPhone of beschermd door de Android Keystore. Hij is uitgesloten van Android-back-ups.
- De server stelt zijn tabellen niet open. Alleen een paar gecontroleerde bewerkingen zijn toegestaan.
- De statistieken bevatten geen enkele ID.
- Vanuit de demo- en testversies wordt niets verstuurd.

## 8. Je rechten

### In alle landen

Je kunt op elk moment:
- een project in de app verwijderen, of de app verwijderen;
- je back-ups verwijderen via je Apple- of Google-account;
- stoppen met delen met je partner: de versleutelde kopie van deze telefoon wordt van de server gewist;
- de anonieme statistieken uitschakelen: Meer › Privacy;
- ons schrijven op discount421@outlook.fr voor al je vragen of verzoeken.

**Eerlijk gezegd is er één beperking.** Wij hebben geen account, geen ID en geen manier om de statistieken of een gedeeld bouwproject aan een persoon te koppelen. Wij kunnen ‘jouw’ statistieken dus niet terugvinden om ze je te laten zien of ze te wissen (artikel 11 van de AVG). Voor het delen is ‘Stoppen met delen’ in de app het veiligste middel.

**Hoe je je rechten uitoefent.**
- Schrijf naar discount421@outlook.fr of naar 9B rue Antoine Durafour, 42420 Lorette, France.
- Dat is kosteloos.
- Wij antwoorden binnen een maand, binnen 30 dagen in Quebec, Canada en Australië, of binnen 20 werkdagen in Nieuw-Zeeland. Deze termijn kan worden verlengd in de gevallen waarin de wet daarin voorziet; dat laten wij je dan weten.
- Wij kunnen je om informatie vragen om je identiteit te controleren, alleen als dat nodig is.

### Europese Unie en Europese Economische Ruimte (AVG)

Je hebt recht op inzage, rectificatie, wissing, beperking, bezwaar en overdraagbaarheid. Je kunt je toestemming op elk moment intrekken.

Je kunt een klacht indienen bij de gegevensbeschermingsautoriteit van je land:

| Land | Autoriteit | Website |
|---|---|---|
| Frankrijk | CNIL | cnil.fr |
| België | Gegevensbeschermingsautoriteit | gegevensbeschermingsautoriteit.be |
| Luxemburg | CNPD | cnpd.public.lu |
| Spanje | AEPD | aepd.es |
| Portugal | CNPD | cnpd.pt |
| Duitsland | de gegevensbeschermingsautoriteit van je deelstaat (Land) | bfdi.bund.de (lijst van de autoriteiten) |
| Oostenrijk | Datenschutzbehörde | dsb.gv.at |
| Italië | Garante per la protezione dei dati personali | garanteprivacy.it |
| Nederland | Autoriteit Persoonsgegevens | autoriteitpersoonsgegevens.nl |
| Ierland | Data Protection Commission | dataprotection.ie |

Omdat de uitgever in Frankrijk is gevestigd, is de CNIL zijn leidende toezichthoudende autoriteit.

### Zwitserland (nDSG)

Je hebt recht op inzage, rectificatie, wissing en bezwaar, en het recht om je gegevens te ontvangen. Autoriteit: Eidgenössischer Datenschutz- und Öffentlichkeitsbeauftragter (EDÖB), edoeb.admin.ch.

### Verenigd Koninkrijk (UK GDPR)

Je hebt dezelfde rechten als in de Europese Unie. Autoriteit: Information Commissioner's Office (ICO), ico.org.uk.

### Quebec (Loi 25)

- Je hebt recht op inzage, rectificatie en intrekking van je toestemming. Je kunt ook vragen om je persoonlijke informatie te ontvangen in een gestructureerd en gangbaar technologisch formaat.
- Voor alle verzoeken of klachten: de Verantwoordelijke voor de bescherming van persoonlijke informatie, op discount421@outlook.fr.
- Je kunt je ook wenden tot de Commission d'accès à l'information du Québec (CAI), cai.gouv.qc.ca.
- Privacy als standaardinstelling: de statistieken staan uit zolang je ze niet hebt geaccepteerd.

### Rest van Canada (PIPEDA)

Je hebt recht op inzage en rectificatie, en je kunt je toestemming intrekken. Autoriteit: Commissariat à la protection de la vie privée du Canada, priv.gc.ca.

### Australië (Privacy Act 1988)

Je kunt vragen om inzage in en correctie van je persoonlijke informatie, en je toestemming intrekken. Autoriteit: Office of the Australian Information Commissioner (OAIC), oaic.gov.au.

### Nieuw-Zeeland (Privacy Act 2020)

Je kunt vragen om inzage in en correctie van je persoonlijke informatie, en je toestemming intrekken. Autoriteit: Office of the Privacy Commissioner, privacy.org.nz.

### Verenigde Arabische Emiraten (federaal wetsdecreet nr. 45 van 2021)

Je kunt vragen om inzage in, correctie of verwijdering van je persoonsgegevens, en je toestemming intrekken. Autoriteit: UAE Data Office.

### Qatar (wet nr. 13 van 2016)

Je kunt vragen om inzage in, correctie of verwijdering van je persoonsgegevens, en je toestemming intrekken. Autoriteit: National Cyber Security Agency (NCSA), ncsa.gov.qa.

### Californië en andere staten van de Verenigde Staten

- **Verzamelde categorieën**: de categorieën die in § 3 worden beschreven (anonieme statistieken als je ze accepteert, technische verbindingsgegevens, versleutelde gegevens voor het delen, e-mails aan de hulpdienst).
- **Derden** die ze kunnen ontvangen: de dienstverleners uit § 5.
- **Je informatie bekijken of corrigeren**: er is geen account. Je gegevens over je bouwproject kun je rechtstreeks in de app wijzigen. Schrijf voor de rest naar discount421@outlook.fr.
- **‘Do Not Track’-signalen**: de app en de website volgen gebruikers niet in de tijd, en evenmin van de ene website of app naar de andere. Ze werken dus op dezelfde manier, of je browser of apparaat nu wel of geen ‘Do Not Track’-signaal stuurt.
- **Tracking door derden**: geen enkele derde mag via de app of de website informatie verzamelen over je online activiteit in de loop van de tijd of op andere diensten.
- **Verkoop en delen**: wij verkopen je informatie niet en delen die niet voor gerichte advertenties.
- **Wijzigingen**: wij informeren je over wijzigingen in dit beleid zoals beschreven in § 10.
- Autoriteit: California Attorney General (oag.ca.gov).

## 9. Kinderen

De app is bedoeld voor volwassenen die een bouwproject beheren. Ze is niet ontworpen voor kinderen. Wij verzamelen niet bewust gegevens over kinderen.

## 10. Wijzigingen in dit beleid

- Wij kunnen dit beleid wijzigen, bijvoorbeeld wanneer de app verandert.
- De datum van inwerkingtreding staat bovenaan de pagina.
- Bij een belangrijke wijziging waarschuwen wij je in de app voordat die van toepassing wordt.
- Als een nieuwe verwerking je toestemming vereist, vragen wij je daar eerst om.

## 11. Contact

- Verwerkingsverantwoordelijke: de uitgever genoemd in punt 1.
- Vragen over je gegevens: discount421@outlook.fr.
- Verantwoordelijke voor de bescherming van persoonlijke informatie: discount421@outlook.fr.
