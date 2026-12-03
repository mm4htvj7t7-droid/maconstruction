# Informativa sulla privacy di ContoCantiere

In vigore dal 3 dicembre 2026. Versione precedente: 2 dicembre 2026.

Questa informativa spiega cosa fa l'app ContoCantiere con i tuoi dati, su iPhone, iPad e Android. A seconda della lingua, l'app può avere un altro nome: MaConstruction (francese), Costitecture (inglese), CuentaObra (spagnolo), Obraçamento (portoghese), Ziegeld (tedesco), ContoCantiere (italiano), Stenen & Centen (olandese). Questa informativa vale per tutte le sue versioni.

## In sintesi

- **Nessun account da creare. Nessuna pubblicità. Nessun tracker pubblicitario.** Non vendiamo alcun dato.
- **I tuoi cantieri restano a casa tua**: sul tuo telefono e nel tuo backup personale iCloud o Google. Noi non vi abbiamo accesso.
- **Condivisione in coppia**: una copia crittografata end-to-end passa dal nostro server. Né noi né il fornitore di hosting possiamo leggerla.
- **Statistiche anonime disattivate per impostazione predefinita.** L'app ti fa una sola domanda. Vengono inviate solo se rispondi «Condividi».
- **Lettura delle fatture sul telefono**: nessuna immagine viene inviata a un servizio esterno per essere letta.
- **Nessuna pubblicità, nessun tracciamento.**
- **Acquisti gestiti da Apple o da Google.** Non vediamo né il tuo nome né il tuo metodo di pagamento.

## 1. Chi è responsabile dei tuoi dati

**Titolare del trattamento**
- Yamin Alouache, imprenditore individuale.
- Indirizzo: 9B rue Antoine Durafour, 42420 Lorette, France.
- E-mail: discount421@outlook.fr.

**Responsabile della protezione delle informazioni personali** (Québec e Canada)
- Questa funzione è indicata con il suo titolo: «Responsabile della protezione delle informazioni personali».
- Contatto: discount421@outlook.fr o 9B rue Antoine Durafour, 42420 Lorette, France.

**Rappresentanti**
- Unione europea: l'editore è stabilito in Francia. Non è necessario alcun rappresentante.
- Svizzera: non è designato alcun rappresentante. La legge svizzera non lo richiede nel nostro caso.
- Regno Unito: la versione 2.0 non vi è proposta per il momento. La questione del rappresentante sarà risolta prima di qualsiasi lancio nel Regno Unito.
- Australia e Nuova Zelanda: non è richiesto alcun rappresentante.
- Emirati Arabi Uniti e Qatar: non è stato designato alcun rappresentante.

## 2. I nostri principi

- Raccogliamo il minor numero possibile di dati.
- Non leggiamo mai il contenuto dei tuoi cantieri.
- Nessun account. L'app non crea alcun identificativo del telefono o dell'utente e non usa identificativi pubblicitari. Su Android, la diagnostica delle librerie di Google ha un proprio identificativo, descritto al § 3.5.
- Nessuna pubblicità, nessun profilo, nessuna rivendita, nessun tracciamento da un'app all'altra.
- Non viene presa alcuna decisione automatizzata che ti riguardi.

## 3. Cosa fa l'app, trattamento per trattamento

### 3.1 Ciò che inserisci resta sul tuo telefono

**Dati interessati.** Cantieri, voci, budget, spese, note di credito, scadenze, preventivi, fatture, foto, documenti, artigiani e loro recapiti, lista acquisti (articoli, prezzi annotati, codici, link, spese di spedizione), paese e valuta del cantiere.

- Tutto viene salvato nell'app, sul tuo dispositivo.
- Noi non riceviamo nulla di tutto ciò.
- I dati restano finché non li elimini: elimina un cantiere, oppure disinstalla l'app.

Se inserisci i recapiti di un artigiano, anche questi restano sul tuo telefono. Non ci vengono mai inviati.

### 3.2 Backup nel tuo iCloud o nel tuo account Google

**iPhone e iPad.** Se iCloud è attivo, i tuoi dati, fatture e preventivi compresi, vengono sincronizzati nel tuo iCloud privato, presso Apple. Solo il tuo account Apple vi ha accesso.

**Android.**
- Il backup del telefono (Google) può conservare il database e le impostazioni dell'app, senza gli allegati (foto e file di fatture e preventivi). Avviene solo se il telefono crittografa i suoi backup, cioè se ha un codice di blocco.
- Se lo attivi, il backup automatico scrive una copia completa (un file ZIP, allegati compresi), al massimo una volta al giorno, nel tuo Google Drive o nella posizione che scegli. Solo il tuo account vi ha accesso.

**Backup manuale (gratuito).** Un solo file contiene tutto. Viene salvato dove scegli tu.

**Chi ne è responsabile?** Questi backup avvengono sul tuo account personale, secondo le tue impostazioni. Apple e Google li gestiscono secondo le proprie informative. Noi non vi abbiamo accesso.

**Durata.** Finché li conservi. Li elimini dalle impostazioni del tuo account Apple o Google.

### 3.3 Condivisione in coppia (ContoCantiere Plus)

**A cosa serve.** Seguire un cantiere in due, su iPhone e Android, senza account. Invitare richiede ContoCantiere Plus; unirsi è gratuito.

**Come protegge i tuoi dati.**
- L'invito crea sul tuo telefono una chiave segreta, generata a caso (256 bit).
- Questa chiave viaggia soltanto nel codice QR o nel link mostrato al tuo partner. È posta dopo il segno «#», che i browser non inviano mai a un server.
- Chiunque abbia questo codice QR o questo link può unirsi al cantiere. Mostralo solo alla persona scelta.
- Il cantiere e i suoi file vengono crittografati sul telefono prima dell'invio (AES-256-GCM, con chiavi derivate tramite HKDF-SHA256). Né noi né il fornitore di hosting possiamo leggerli.
- La sincronizzazione avviene quando l'app è aperta.

**Cosa passa dal server.**
- Lo stato crittografato del cantiere, depositato da ciascun telefono.
- Le fatture, i preventivi e le foto crittografati che l'altro telefono richiede.
- L'impronta (hash) del token di accesso alla condivisione. Il server non conserva mai il token stesso, né la chiave.

**Cosa vede il server.**
- Un numero di condivisione e un numero di dispositivo, generati a caso.
- L'identificativo dei documenti scambiati, la dimensione dei dati e le date degli scambi.
- L'indirizzo IP, nei log tecnici del fornitore di hosting.

Non vede alcun nome, alcun importo, alcun fornitore, alcuna fattura leggibile.

**Base giuridica.** L'esecuzione del servizio che richiedi (articolo 6.1.b del GDPR).

**Tempi di conservazione.**

| Dato | Durata |
|---|---|
| File crittografato (fattura, preventivo, foto) | cancellato appena l'altro telefono lo ha ricevuto, e al più tardi dopo 30 giorni |
| Stato crittografato del cantiere | finché la condivisione è utilizzata; cancellato al più tardi dopo 13 mesi senza alcun accesso |
| Indirizzo IP nei log del fornitore di hosting | 1 giorno |

**Interrompere.** Altro › «Interrompi la condivisione su questo telefono» cancella dal server la copia di questo telefono. Quando nessun telefono partecipa più, la condivisione scompare. Il tuo cantiere resta sul tuo telefono.

### 3.4 Statistiche di utilizzo anonime

**Disattivate per impostazione predefinita.** All'inizio, l'app fa una sola domanda, «Statistiche anonime», con due risposte di pari evidenza: «Condividi» e «Non condividere».
- Per un nuovo utente, la domanda arriva dopo la creazione del suo primo cantiere.
- Finché non hai risposto «Condividi», non viene contato né inviato nulla.
- Se usavi già una versione precedente, la domanda ti viene posta al primo avvio della versione 2.0. Non viene inviato nulla prima della tua risposta. Se avevi già disattivato le statistiche, restano disattivate e la domanda non viene riproposta.
- Puoi cambiare idea in qualsiasi momento, gratuitamente: Altro › Privacy › Statistiche anonime.

**A cosa servono.** Sapere quante persone usano l'app, con quale frequenza e quali funzioni sono più utilizzate, per migliorarla. Nient'altro.

**Cosa viene inviato** al server di Supabase (Francoforte), se hai risposto «Condividi», sotto forma di un piccolo riepilogo a ogni utilizzo:
- il tipo di telefono (iPhone o Android), la versione dell'app e la regione impostata sul telefono (per esempio «FR»), mai la tua posizione;
- il giorno; se si tratta della prima apertura o del primo utilizzo della giornata;
- il numero di giorni dall'utilizzo precedente e dall'installazione (contati su 13 mesi al massimo);
- il tempo trascorso nell'app;
- la formula utilizzata: gratuita, Plus mensile, Plus annuale o Plus a vita;
- contatori di un elenco chiuso, per esempio «cantiere creato», «spesa aggiunta», «nota di credito aggiunta», «articolo della lista acquisti aggiunto», «prezzo annotato aggiunto», «preventivo di confronto scelto», «report PDF», «condivisione attivata», «offerta Plus consultata», «acquisto Plus».

**Cosa non viene mai inviato.** Nessun importo né budget. Nessuna fattura, nessun preventivo, nessuna foto. Nessun nome di cantiere, di voce, di artigiano, di articolo o di fornitore. Nessun codice, nessun link, nessun indirizzo, nessun recapito. Nessun testo inserito. Nessun identificativo del telefono o dell'utente.

Ogni riepilogo porta soltanto un numero generato a caso solo per lui. Questo numero serve a non contare due volte lo stesso riepilogo se la connessione si interrompe.

**Cosa viene conservato.** Alla ricezione, il riepilogo viene aggiunto a totali giornalieri (per esempio «12 report PDF il 3 marzo su iPhone»), poi dimenticato. Non viene conservata alcuna riga per telefono o per persona.

**Base giuridica.** Il tuo consenso (articolo 6.1.a del GDPR e norme sull'accesso alle informazioni del telefono). Puoi revocarlo in qualsiasi momento. La revoca non pregiudica gli invii già effettuati.

**Tempi di conservazione.**

| Dato | Dove | Durata |
|---|---|---|
| Riepiloghi in attesa di invio (senza connessione) | sul telefono | 30 giorni al massimo, 100 riepiloghi al massimo |
| Data di installazione e data dell'ultimo utilizzo | sul telefono | 13 mesi al massimo |
| Riepilogo ricevuto | server | aggiunto subito ai totali, poi dimenticato |
| Numeri anti-doppione | server | 40 giorni |
| Totali giornalieri | server | 25 mesi |
| Indirizzo IP nei log del fornitore di hosting | server | 1 giorno |

Se disattivi le statistiche, tutto ciò che serviva loro sul telefono viene cancellato.

### 3.5 Fotocamera e lettura delle fatture

- La fotocamera serve soltanto, su tua richiesta, a fotografare o scansionare fatture e preventivi e a leggere il codice QR d'invito del tuo partner.
- La lettura automatica (importo, data, fornitore) avviene sul telefono. Nessuna immagine viene inviata a un servizio esterno per essere letta.
- **Su iPhone e iPad**, la lettura usa le funzioni integrate di Apple (Vision, PDFKit). Non viene inviato nulla.
- **Su Android**, il riconoscimento del testo di ML Kit è integrato nell'app. Lo scanner di documenti e il lettore di codici QR provengono dai servizi Google Play. Queste librerie di Google inviano a Google, in forma crittografata, informazioni tecniche di diagnostica: modello e versione del telefono, versione dell'app, prestazioni (tempo di elaborazione), codici di errore e un identificativo proprio di ogni installazione. Non inviano né le tue fatture, né i testi letti, né i tuoi recapiti. Google tratta queste informazioni secondo le proprie regole.

### 3.6 Promemoria

I promemoria di pagamento e di consegna (ContoCantiere Plus) sono notifiche programmate sul tuo telefono. Non passano da alcun server. Il telefono ti chiede prima l'autorizzazione a mostrare notifiche.

### 3.7 Link della lista acquisti

- Un link salvato nella lista acquisti si apre nel tuo browser, solo quando lo tocchi.
- Il sito visitato vede la tua visita come qualsiasi altra visita. Si applica la sua informativa sulla privacy.
- Noi non riceviamo nulla. L'app non aggiunge al link alcun codice di tracciamento.

### 3.8 Acquisti di ContoCantiere Plus

- Gli acquisti sono trattati dall'App Store (Apple) o da Google Play, secondo le loro condizioni. Agiscono come titolari di questi dati.
- L'app verifica sul telefono, presso lo store, se Plus è attivo.
- Non riceviamo né il tuo nome, né i tuoi recapiti, né il tuo metodo di pagamento. Vediamo soltanto i totali delle vendite forniti da Apple e Google.

### 3.9 Pagina d'invito e sito internet

- La pagina d'invito e il sito dell'app non contengono né cookie, né statistiche, né script esterni. La pagina d'invito non invia nulla: la chiave resta dopo il «#».
- Come per qualsiasi sito, il fornitore di hosting del sito vede l'indirizzo IP dei visitatori nei suoi log tecnici.
- Fornitore di hosting del sito: GitHub Pages, servizio di GitHub, Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, Stati Uniti.

### 3.10 Quando ci scrivi

- **Dati.** Il tuo indirizzo e-mail, il tuo messaggio e ciò che scegli di allegare.
- **Scopo.** Risponderti.
- **Base giuridica.** Il nostro legittimo interesse a rispondere alle domande (articolo 6.1.f del GDPR), oppure l'esecuzione del contratto se parli del tuo acquisto.
- **Durata.** Al massimo 2 anni e 3 mesi dopo l'ultimo scambio. Facciamo questa verifica noi stessi una volta al trimestre: le conversazioni il cui ultimo messaggio ha più di 2 anni vengono allora cancellate, anche dalla cartella degli elementi eliminati. Non c'è cancellazione automatica.
- **Fornitore del servizio di posta.** Microsoft (servizio Outlook.com), che riceve le e-mail inviate all'indirizzo di assistenza.

Consiglio: non inviare fatture né dati personali che non servono alla tua domanda.

### 3.11 Statistiche degli store

Apple e Google possono fornire allo sviluppatore cifre globali e anonime: numero di download, paesi, rapporti sugli arresti anomali. Dipende dalle impostazioni di condivisione del tuo telefono. Puoi modificarle nelle impostazioni sulla privacy del tuo telefono.

### 3.12 Richiesta di valutazione

L'app può proporti di valutarla, tramite il sistema ufficiale dell'App Store (Apple) o di Google Play. Il tuo voto e la tua recensione sono gestiti dallo store, secondo le sue regole. L'app non li riceve.

## 4. Tabella riepilogativa

| Trattamento | Dati | Base giuridica | Durata | Chi vi accede |
|---|---|---|---|---|
| Utilizzo dell'app | ciò che inserisci | — (resta sul tuo telefono) | fino all'eliminazione | solo tu |
| Backup iCloud o Google | copia dei tuoi dati | — (il tuo account personale) | secondo le tue impostazioni | il tuo account Apple o Google |
| Condivisione in coppia | dati crittografati, numeri generati a caso, indirizzo IP | contratto (6.1.b) | vedi § 3.3 | il tuo partner; Supabase (senza poterli leggere) |
| Statistiche anonime | riepilogo di utilizzo, indirizzo IP | consenso (6.1.a) | vedi § 3.4 | l'editore; Supabase |
| Diagnostica ML Kit (Android) | informazioni tecniche | legittimo interesse (6.1.f) | secondo Google | Google |
| Acquisti Plus | dati di acquisto | contratto, presso Apple o Google | secondo Apple o Google | Apple o Google |
| Messaggi all'assistenza | e-mail, messaggio | legittimo interesse (6.1.f) | al massimo 2 anni e 3 mesi dopo l'ultimo scambio (verifica manuale ogni trimestre) | l'editore; fornitore del servizio di posta |

## 5. Fornitori e destinatari

| Fornitore | Ruolo | Luogo |
|---|---|---|
| Supabase Pte. Ltd (Singapore) | responsabile del trattamento: hosting del server di condivisione e delle statistiche | Unione europea (Francoforte, Germania) |
| Apple | store, pagamenti, iCloud; titolare dei propri trattamenti | secondo Apple |
| Google | store, pagamenti, backup Google, ML Kit; titolare dei propri trattamenti | secondo Google |
| GitHub, Inc. (GitHub Pages) | hosting del sito e della pagina d'invito | Stati Uniti |
| Microsoft (Outlook.com) | ricezione delle e-mail di assistenza | secondo Microsoft |

- Supabase si avvale di propri fornitori tecnici, per esempio per l'infrastruttura e la protezione della rete. Sono disciplinati dall'accordo sul trattamento dei dati di Supabase.
- Non trasmettiamo i tuoi dati a nessun altro, salvo se la legge ci obbliga a farlo.

## 6. Dati trattati fuori dal tuo paese

- I dati del server sono conservati nell'Unione europea.
- Supabase Pte. Ltd è una società con sede a Singapore, fuori dall'Unione europea. Un accesso dall'esterno dell'Unione europea resta possibile, per esempio per l'assistenza tecnica. È disciplinato dalle clausole contrattuali tipo della Commissione europea, previste dal contratto di Supabase.
- Per il Regno Unito e la Svizzera, queste clausole si applicano con le integrazioni previste dalla loro legge.
- Il sito è ospitato negli Stati Uniti da GitHub (§ 3.9). Le e-mail di assistenza sono ricevute da Microsoft (§ 3.10).
- **Canada e Québec**: le tue informazioni possono essere trattate fuori dal Canada e fuori dal Québec, in particolare nell'Unione europea e negli Stati Uniti. Restano protette dalle misure descritte qui.
- **Australia e Nuova Zelanda**: le tue informazioni possono essere trattate fuori dal tuo paese, in particolare nell'Unione europea e negli Stati Uniti. Restano protette dalle misure descritte qui.
- **Emirati Arabi Uniti e Qatar**: i tuoi dati personali possono essere trattati fuori dal tuo paese, in particolare nell'Unione europea e negli Stati Uniti. Restano protetti dalle misure descritte qui.

## 7. Sicurezza

- Tutte le connessioni sono crittografate (HTTPS).
- La condivisione in coppia è crittografata end-to-end (chiave a 256 bit, AES-256-GCM, chiavi derivate tramite HKDF-SHA256). La chiave non viene mai inviata al server, che conserva solo l'impronta del token di accesso.
- Sul telefono, la chiave di condivisione è conservata nel portachiavi dell'iPhone o protetta dal Keystore di Android. È esclusa dai backup Android.
- Il server non espone le sue tabelle. Sono consentite solo alcune operazioni controllate.
- Le statistiche non contengono alcun identificativo.
- Nessun invio avviene dalle versioni dimostrative e di prova.

## 8. I tuoi diritti

### In tutti i paesi

Puoi in qualsiasi momento:
- eliminare un cantiere nell'app, oppure disinstallare l'app;
- eliminare i tuoi backup dal tuo account Apple o Google;
- interrompere la condivisione in coppia: la copia crittografata di questo telefono viene cancellata dal server;
- disattivare le statistiche anonime: Altro › Privacy;
- scriverci a discount421@outlook.fr per qualsiasi domanda o richiesta.

**Un limite, in tutta onestà.** Non abbiamo né account, né identificativi, né modo di collegare le statistiche o una condivisione a una persona. Non possiamo quindi ritrovare le «tue» statistiche per mostrartele o cancellarle (articolo 11 del GDPR). Per la condivisione, lo strumento più sicuro è «Interrompi la condivisione» nell'app.

**Come esercitare i tuoi diritti.**
- Scrivi a discount421@outlook.fr o a 9B rue Antoine Durafour, 42420 Lorette, France.
- È gratuito.
- Rispondiamo entro un mese, entro 30 giorni in Québec, in Canada e in Australia, oppure entro 20 giorni lavorativi in Nuova Zelanda. Questo termine può essere prorogato nei casi previsti dalla legge; in tal caso te lo comunicheremo.
- Possiamo chiederti un'informazione per verificare la tua identità, solo se necessario.

### Unione europea e Spazio economico europeo (GDPR)

Hai il diritto di accesso, di rettifica, di cancellazione, di limitazione, di opposizione e di portabilità. Puoi revocare il tuo consenso in qualsiasi momento.

Puoi proporre reclamo all'autorità di protezione dei dati del tuo paese:

| Paese | Autorità | Sito |
|---|---|---|
| Francia | CNIL | cnil.fr |
| Belgio | Autorité de protection des données | autoriteprotectiondonnees.be |
| Lussemburgo | CNPD | cnpd.public.lu |
| Spagna | AEPD | aepd.es |
| Portogallo | CNPD | cnpd.pt |
| Germania | autorità di protezione dei dati del tuo Land | bfdi.bund.de (elenco delle autorità) |
| Austria | Datenschutzbehörde | dsb.gv.at |
| Italia | Garante per la protezione dei dati personali | garanteprivacy.it |
| Paesi Bassi | Autoriteit Persoonsgegevens | autoriteitpersoonsgegevens.nl |
| Irlanda | Data Protection Commission | dataprotection.ie |

Poiché l'editore è stabilito in Francia, la CNIL è la sua autorità capofila.

### Svizzera (nLPD)

Hai il diritto di accesso, di rettifica, di cancellazione e di opposizione, nonché il diritto di ricevere i tuoi dati. Autorità: Incaricato federale della protezione dei dati e della trasparenza (IFPDT), edoeb.admin.ch.

### Regno Unito (UK GDPR)

Hai gli stessi diritti che nell'Unione europea. Autorità: Information Commissioner's Office (ICO), ico.org.uk.

### Québec (Legge 25)

- Hai il diritto di accesso, di rettifica e di revoca del consenso. Puoi anche chiedere di ricevere le tue informazioni in un formato tecnologico strutturato e di uso comune.
- Per qualsiasi richiesta o reclamo: il Responsabile della protezione delle informazioni personali, a discount421@outlook.fr.
- Puoi anche rivolgerti alla Commission d'accès à l'information du Québec (CAI), cai.gouv.qc.ca.
- Privacy per impostazione predefinita: le statistiche sono disattivate finché non le hai accettate.

### Resto del Canada (PIPEDA)

Hai il diritto di accesso e di rettifica e puoi revocare il tuo consenso. Autorità: Commissariat à la protection de la vie privée du Canada (Office of the Privacy Commissioner of Canada), priv.gc.ca.

### Australia (Privacy Act 1988)

Puoi chiedere l'accesso alle tue informazioni personali e la loro correzione, e revocare il tuo consenso. Autorità: Office of the Australian Information Commissioner (OAIC), oaic.gov.au.

### Nuova Zelanda (Privacy Act 2020)

Puoi chiedere l'accesso alle tue informazioni personali e la loro correzione, e revocare il tuo consenso. Autorità: Office of the Privacy Commissioner, privacy.org.nz.

### Emirati Arabi Uniti (decreto-legge federale n. 45 del 2021)

Puoi chiedere l'accesso ai tuoi dati personali, la loro correzione o cancellazione, e revocare il tuo consenso. Autorità: UAE Data Office.

### Qatar (legge n. 13 del 2016)

Puoi chiedere l'accesso ai tuoi dati personali, la loro correzione o cancellazione, e revocare il tuo consenso. Autorità: National Cyber Security Agency (NCSA), ncsa.gov.qa.

### California e altri Stati degli Stati Uniti

- **Categorie raccolte**: quelle descritte al § 3 (statistiche anonime se le accetti, dati tecnici di connessione, dati di condivisione crittografati, e-mail all'assistenza).
- **Terzi** che possono riceverle: i fornitori del § 5.
- **Esaminare o correggere le tue informazioni**: non esiste un account. I dati del tuo cantiere sono modificabili direttamente nell'app. Per il resto, scrivi a discount421@outlook.fr.
- **Segnali «Do Not Track»**: l'app e il sito non tracciano gli utenti nel tempo né da un sito o da un'app all'altra. Funzionano quindi allo stesso modo, che il tuo browser o il tuo dispositivo invii o meno un segnale «Do Not Track».
- **Tracciamento da parte di terzi**: nessun terzo è autorizzato a raccogliere, tramite l'app o il sito, informazioni sulla tua attività online nel tempo o su altri servizi.
- **Vendita e condivisione**: non vendiamo le tue informazioni e non le condividiamo per finalità di pubblicità mirata.
- **Modifiche**: ti informiamo delle modifiche a questa informativa come indicato al § 10.
- Autorità: Procuratore generale della California (oag.ca.gov).

## 9. Minori

L'app si rivolge agli adulti che gestiscono un cantiere. Non è pensata per i minori. Non raccogliamo consapevolmente alcun dato che li riguardi.

## 10. Modifiche a questa informativa

- Possiamo modificare questa informativa, per esempio quando l'app cambia.
- La data di entrata in vigore è indicata in cima alla pagina.
- Per una modifica importante, ti avvisiamo nell'app prima che si applichi.
- Se un nuovo trattamento richiede il tuo consenso, te lo chiederemo prima.

## 11. Contatti

- Titolare del trattamento: l'editore indicato al punto 1.
- Domande sui tuoi dati: discount421@outlook.fr.
- Responsabile della protezione delle informazioni personali: discount421@outlook.fr.
