# Politique de confidentialité de MaConstruction

En vigueur le 3 décembre 2026. Version précédente : 2 décembre 2026.

Cette politique explique ce que l'application MaConstruction fait de vos données, sur iPhone, iPad et Android. Selon la langue, l'application peut porter un autre nom : MaConstruction (français), Costitecture (anglais), CuentaObra (espagnol), Obraçamento (portugais), Ziegeld (allemand), ContoCantiere (italien), Stenen & Centen (néerlandais). Cette politique vaut pour toutes ses versions.

## En résumé

- **Aucun compte à créer. Aucune publicité. Aucun traceur publicitaire.** Nous ne vendons aucune donnée.
- **Vos chantiers restent chez vous** : sur votre téléphone, et dans votre propre sauvegarde iCloud ou Google. Nous n'y avons pas accès.
- **Partage en couple** : une copie chiffrée de bout en bout passe par notre serveur. Ni nous ni l'hébergeur ne pouvons la lire.
- **Statistiques anonymes désactivées par défaut.** L'application vous pose une seule question. Elles ne sont envoyées que si vous répondez « Partager ».
- **Lecture des factures sur le téléphone** : aucune image n'est envoyée à un service extérieur pour être lue.
- **Aucune publicité, aucun pistage.**
- **Achats gérés par Apple ou Google.** Nous ne voyons ni votre nom ni votre moyen de paiement.

## 1. Qui est responsable de vos données

**Responsable du traitement**
- Yamin Alouache, entrepreneur individuel.
- Adresse : 9B rue Antoine Durafour, 42420 Lorette, France.
- E-mail : discount421@outlook.fr.

**Responsable de la protection des renseignements personnels** (Québec et Canada)
- Cette fonction est désignée par son titre : « Responsable de la protection des renseignements personnels ».
- Contact : discount421@outlook.fr ou 9B rue Antoine Durafour, 42420 Lorette, France.

**Représentants**
- Union européenne : l'éditeur est établi en France. Aucun représentant n'est nécessaire.
- Suisse : aucun représentant n'est désigné. La loi suisse ne l'exige pas dans notre cas.
- Royaume-Uni : la version 2.0 n'y est pas proposée pour le moment. La question du représentant sera réglée avant tout lancement au Royaume-Uni.
- Australie et Nouvelle-Zélande : aucun représentant n'est exigé.
- Émirats arabes unis et Qatar : aucun représentant n'est désigné.

## 2. Nos principes

- Nous collectons le moins de données possible.
- Nous ne lisons jamais le contenu de vos chantiers.
- Pas de compte. L'application ne crée aucun identifiant de téléphone ou d'utilisateur et n'utilise pas d'identifiant publicitaire. Sur Android, les diagnostics des bibliothèques de Google ont leur propre identifiant, décrit au § 3.5.
- Pas de publicité, pas de profil, pas de revente, pas de suivi d'une application à l'autre.
- Aucune décision automatique n'est prise à votre sujet.

## 3. Ce que fait l'application, traitement par traitement

### 3.1 Ce que vous saisissez reste sur votre téléphone

**Données concernées.** Projets, lots, budget, dépenses, avoirs, échéances, devis (soumissions au Québec), factures, photos, documents, artisans et leurs coordonnées, liste d'achats (articles, prix relevés, références, liens, frais de livraison), pays et devise du chantier.

- Tout est enregistré dans l'application, sur votre appareil.
- Nous ne recevons rien de tout cela.
- Les données restent tant que vous ne les supprimez pas : supprimez un projet, ou désinstallez l'application.

Si vous saisissez les coordonnées d'un artisan, elles restent aussi sur votre téléphone. Elles ne nous sont jamais envoyées.

### 3.2 Sauvegarde dans votre iCloud ou votre compte Google

**iPhone et iPad.** Si iCloud est activé, vos données, factures et devis compris, sont synchronisées dans votre iCloud privé, chez Apple. Seul votre compte Apple y a accès.

**Android.**
- La sauvegarde du téléphone (Google) peut conserver la base de l'application et ses réglages, sans les pièces jointes (photos et fichiers des factures et devis). Elle n'a lieu que si le téléphone chiffre ses sauvegardes, c'est-à-dire s'il a un code de verrouillage.
- Si vous l'activez, la sauvegarde automatique écrit une copie complète (un fichier ZIP, pièces jointes comprises), au plus une fois par jour, dans votre Google Drive ou à l'emplacement que vous choisissez. Seul votre compte y a accès.

**Sauvegarde manuelle (gratuite).** Un seul fichier contient tout. Il est enregistré là où vous le choisissez.

**Qui est responsable ?** Ces sauvegardes se font sur votre propre compte, selon vos réglages. Apple et Google les gèrent selon leurs propres politiques. Nous n'y avons pas accès.

**Durée.** Tant que vous les gardez. Vous les supprimez depuis les réglages de votre compte Apple ou Google.

### 3.3 Partage en couple (MaConstruction Plus)

**À quoi il sert.** Suivre un chantier à deux, sur iPhone et Android, sans compte. Inviter demande MaConstruction Plus ; rejoindre est gratuit.

**Comment il protège vos données.**
- L'invitation crée sur votre téléphone une clé secrète, tirée au hasard (256 bits).
- Cette clé voyage seulement dans le QR code ou le lien montré à votre conjoint. Elle est placée après le signe « # », que les navigateurs n'envoient jamais à un serveur.
- Toute personne qui a ce QR code ou ce lien peut rejoindre le chantier. Ne le montrez qu'à la personne choisie.
- Le chantier et ses fichiers sont chiffrés sur le téléphone avant l'envoi (AES-256-GCM, avec des clés dérivées par HKDF-SHA256). Ni nous ni l'hébergeur ne pouvons les lire.
- La synchronisation a lieu quand l'application est ouverte.

**Ce qui passe par le serveur.**
- L'état chiffré du chantier, déposé par chaque téléphone.
- Les factures, devis et photos chiffrés que l'autre téléphone demande.
- L'empreinte du jeton d'accès au partage. Le serveur ne garde jamais le jeton lui-même, ni la clé.

**Ce que le serveur voit.**
- Un numéro de partage et un numéro d'appareil, tirés au hasard.
- L'identifiant des documents échangés, la taille des données et les dates d'échange.
- L'adresse IP, dans les journaux techniques de l'hébergeur.

Il ne voit aucun nom, aucun montant, aucun fournisseur, aucune facture lisible.

**Base légale.** L'exécution du service que vous demandez (article 6.1.b du RGPD).

**Durées de conservation.**

| Donnée | Durée |
|---|---|
| Fichier chiffré (facture, devis, photo) | effacé dès que l'autre téléphone l'a reçu, et au plus tard après 30 jours |
| État chiffré du chantier | tant que le partage est utilisé ; effacé au plus tard après 13 mois sans aucune visite |
| Adresse IP dans les journaux de l'hébergeur | 1 jour |

**Arrêter.** Plus › « Arrêter le partage sur ce téléphone » efface du serveur la copie de ce téléphone. Quand plus aucun téléphone ne participe, le partage disparaît. Votre chantier reste sur votre téléphone.

### 3.4 Statistiques d'utilisation anonymes

**Désactivées par défaut.** Au début de l'utilisation, l'application pose une seule question, « Statistiques anonymes », avec deux réponses de même importance : « Partager » et « Ne pas partager ».
- Pour un nouvel utilisateur, la question vient après la création de son premier chantier.
- Tant que vous n'avez pas répondu « Partager », rien n'est compté ni envoyé.
- Si vous utilisiez déjà une version précédente, la question vous est posée au premier lancement de la version 2.0. Rien n'est envoyé avant votre réponse. Si vous aviez déjà désactivé les statistiques, elles restent désactivées et la question n'est pas reposée.
- Vous changez d'avis à tout moment, gratuitement : Plus › Confidentialité › Statistiques anonymes.

**À quoi elles servent.** Savoir combien de personnes utilisent l'application, à quelle fréquence, et quelles fonctions servent le plus, pour l'améliorer. Rien d'autre.

**Ce qui est envoyé** au serveur de Supabase (Francfort), si vous avez répondu « Partager », sous la forme d'un petit résumé à chaque utilisation :
- le type de téléphone (iPhone ou Android), la version de l'application et la région réglée sur le téléphone (par exemple « FR »), jamais votre position ;
- le jour ; s'il s'agit de la première ouverture ou de la première utilisation du jour ;
- le nombre de jours depuis l'utilisation précédente et depuis l'installation (compté sur 13 mois au plus) ;
- le temps passé dans l'application ;
- la formule utilisée : gratuite, Plus mensuel, Plus annuel ou Plus à vie ;
- des compteurs d'une liste fermée, par exemple « chantier créé », « dépense ajoutée », « avoir ajouté », « article de liste d'achats ajouté », « prix relevé ajouté », « devis de comparaison choisi », « rapport PDF », « partage activé », « offre Plus consultée », « achat Plus ».

**Ce qui n'est jamais envoyé.** Aucun montant ni budget. Aucune facture, aucun devis, aucune photo. Aucun nom de chantier, de lot, d'artisan, d'article ou de fournisseur. Aucune référence, aucun lien, aucune adresse, aucune coordonnée. Aucun texte saisi. Aucun identifiant de téléphone ou d'utilisateur.

Chaque résumé porte seulement un numéro tiré au hasard pour lui seul. Ce numéro sert à ne pas compter deux fois le même résumé si la connexion coupe.

**Ce qui est conservé.** À la réception, le résumé est ajouté à des totaux par jour (par exemple « 12 rapports PDF le 3 mars sur iPhone »), puis oublié. Aucune ligne par téléphone ou par personne n'est gardée.

**Base légale.** Votre consentement (article 6.1.a du RGPD et règles sur l'accès aux informations du téléphone). Vous pouvez le retirer à tout moment. Le retrait ne remet pas en cause les envois déjà faits.

**Durées de conservation.**

| Donnée | Où | Durée |
|---|---|---|
| Résumés en attente d'envoi (sans connexion) | sur le téléphone | 30 jours au plus, 100 résumés au plus |
| Date d'installation et date de la dernière utilisation | sur le téléphone | 13 mois au plus |
| Résumé reçu | serveur | aussitôt ajouté aux totaux, puis oublié |
| Numéros anti-doublon | serveur | 40 jours |
| Totaux par jour | serveur | 25 mois |
| Adresse IP dans les journaux de l'hébergeur | serveur | 1 jour |

Si vous désactivez les statistiques, tout ce qui leur servait sur le téléphone est effacé.

### 3.5 Appareil photo et lecture des factures

- L'appareil photo sert seulement, à votre demande, à photographier ou scanner vos factures et devis, et à lire le QR code d'invitation de votre conjoint.
- La lecture automatique (montant, date, fournisseur) se fait sur le téléphone. Aucune image n'est envoyée à un service extérieur pour être lue.
- **Sur iPhone et iPad**, la lecture utilise les fonctions intégrées d'Apple (Vision, PDFKit). Rien n'est envoyé.
- **Sur Android**, la reconnaissance de texte de ML Kit est intégrée à l'application. Le scanner de documents et le lecteur de QR code viennent des services Google Play. Ces bibliothèques de Google envoient à Google, de façon chiffrée, des informations techniques de diagnostic : modèle et version du téléphone, version de l'application, performances (temps de traitement), codes d'erreur, et un identifiant propre à chaque installation. Elles n'envoient ni vos factures, ni les textes lus, ni vos coordonnées. Google traite ces informations selon ses propres règles.

### 3.6 Rappels

Les rappels de paiement et de livraison (MaConstruction Plus) sont des notifications programmées sur votre téléphone. Ils ne passent par aucun serveur. Le téléphone vous demande d'abord l'autorisation d'afficher des notifications.

### 3.7 Liens de la liste d'achats

- Un lien enregistré dans la liste d'achats s'ouvre dans votre navigateur, seulement quand vous le touchez.
- Le site visité voit votre visite comme toute autre visite. Sa propre politique de confidentialité s'applique.
- Nous ne recevons rien. L'application n'ajoute aucun code de suivi au lien.

### 3.8 Achats MaConstruction Plus

- Les achats sont traités par l'App Store (Apple) ou Google Play, selon leurs propres conditions. Ils agissent comme responsables de ces données.
- L'application vérifie sur le téléphone, auprès du magasin, si Plus est actif.
- Nous ne recevons ni votre nom, ni vos coordonnées, ni votre moyen de paiement. Nous voyons seulement des totaux de ventes fournis par Apple et Google.

### 3.9 Page d'invitation et site internet

- La page d'invitation et le site de l'application ne contiennent ni cookie, ni statistiques, ni script extérieur. La page d'invitation n'envoie rien : la clé reste après le « # ».
- Comme pour tout site, l'hébergeur du site voit l'adresse IP des visiteurs dans ses journaux techniques.
- Hébergeur du site : GitHub Pages, service de GitHub, Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, États-Unis.

### 3.10 Quand vous nous écrivez

- **Données.** Votre adresse e-mail, votre message, et ce que vous choisissez d'y joindre.
- **But.** Vous répondre.
- **Base légale.** Notre intérêt légitime à répondre aux questions (article 6.1.f du RGPD), ou l'exécution du contrat si vous parlez de votre achat.
- **Durée.** Au plus 2 ans et 3 mois après le dernier échange. Nous faisons ce tri nous-mêmes une fois par trimestre : les échanges dont le dernier message a plus de 2 ans sont alors effacés, y compris du dossier des éléments supprimés. Il n'y a pas de suppression automatique.
- **Prestataire de messagerie.** Microsoft (service Outlook.com), qui reçoit les e-mails envoyés à l'adresse d'assistance.

Conseil : n'envoyez pas de facture ni de donnée personnelle qui n'est pas utile à votre question.

### 3.11 Statistiques des magasins

Apple et Google peuvent fournir au développeur des chiffres globaux et anonymes : nombre de téléchargements, pays, rapports de plantage. Cela dépend des réglages de partage de votre téléphone. Vous pouvez les modifier dans les réglages de confidentialité de votre téléphone.

### 3.12 Demande d'avis

L'application peut vous proposer de la noter, par le système officiel de l'App Store (Apple) ou de Google Play. Votre note et votre avis sont traités par le magasin, selon ses propres règles. L'application ne les reçoit pas.

## 4. Tableau récapitulatif

| Traitement | Données | Base légale | Durée | Qui y accède |
|---|---|---|---|---|
| Utilisation de l'application | ce que vous saisissez | — (reste sur votre téléphone) | jusqu'à suppression | vous seul |
| Sauvegarde iCloud ou Google | copie de vos données | — (votre propre compte) | selon vos réglages | votre compte Apple ou Google |
| Partage en couple | données chiffrées, numéros tirés au hasard, adresse IP | contrat (6.1.b) | voir § 3.3 | votre conjoint ; Supabase (sans pouvoir lire) |
| Statistiques anonymes | résumé d'utilisation, adresse IP | consentement (6.1.a) | voir § 3.4 | l'éditeur ; Supabase |
| Diagnostics ML Kit (Android) | informations techniques | intérêt légitime (6.1.f) | selon Google | Google |
| Achats Plus | données d'achat | contrat, chez Apple ou Google | selon Apple ou Google | Apple ou Google |
| Messages à l'assistance | e-mail, message | intérêt légitime (6.1.f) | au plus 2 ans et 3 mois après le dernier échange (tri manuel chaque trimestre) | l'éditeur ; prestataire de messagerie |

## 5. Prestataires et destinataires

| Prestataire | Rôle | Lieu |
|---|---|---|
| Supabase Pte. Ltd (Singapour) | sous-traitant : hébergement du serveur de partage et des statistiques | Union européenne (Francfort, Allemagne) |
| Apple | magasin, paiements, iCloud ; responsable de ses propres traitements | selon Apple |
| Google | magasin, paiements, sauvegarde Google, ML Kit ; responsable de ses propres traitements | selon Google |
| GitHub, Inc. (GitHub Pages) | hébergement du site et de la page d'invitation | États-Unis |
| Microsoft (Outlook.com) | réception des e-mails d'assistance | selon Microsoft |

- Supabase s'appuie sur ses propres prestataires techniques, par exemple pour l'infrastructure et la protection du réseau. Ils sont encadrés par le contrat de traitement des données de Supabase.
- Nous ne transmettons vos données à personne d'autre, sauf si la loi nous y oblige.

## 6. Données traitées hors de votre pays

- Les données du serveur sont stockées dans l'Union européenne.
- Supabase Pte. Ltd est une société établie à Singapour, hors de l'Union européenne. Un accès depuis l'extérieur de l'Union européenne reste possible, par exemple pour le support technique. Il est encadré par les clauses contractuelles types de la Commission européenne, prévues dans le contrat de Supabase.
- Pour le Royaume-Uni et la Suisse, ces clauses s'appliquent avec les compléments prévus par leur loi.
- Le site est hébergé aux États-Unis par GitHub (§ 3.9). Les e-mails d'assistance sont reçus par Microsoft (§ 3.10).
- **Canada et Québec** : vos renseignements peuvent être traités hors du Canada et hors du Québec, notamment dans l'Union européenne et aux États-Unis. Ils restent protégés par les mesures décrites ici.
- **Australie et Nouvelle-Zélande** : vos informations peuvent être traitées hors de votre pays, notamment dans l'Union européenne et aux États-Unis. Elles restent protégées par les mesures décrites ici.
- **Émirats arabes unis et Qatar** : vos données personnelles peuvent être traitées hors de votre pays, notamment dans l'Union européenne et aux États-Unis. Elles restent protégées par les mesures décrites ici.

## 7. Sécurité

- Toutes les connexions sont chiffrées (HTTPS).
- Le partage en couple est chiffré de bout en bout (clé de 256 bits, AES-256-GCM, clés dérivées par HKDF-SHA256). La clé n'est jamais envoyée au serveur, qui ne garde que l'empreinte du jeton d'accès.
- Sur le téléphone, la clé de partage est rangée dans le trousseau de l'iPhone ou protégée par le Keystore d'Android. Elle est exclue des sauvegardes Android.
- Le serveur n'expose pas ses tables. Seules quelques opérations contrôlées sont permises.
- Les statistiques ne contiennent aucun identifiant.
- Aucun envoi n'a lieu depuis les versions de démonstration et de test.

## 8. Vos droits

### Dans tous les pays

Vous pouvez à tout moment :
- supprimer un projet dans l'application, ou désinstaller l'application ;
- supprimer vos sauvegardes depuis votre compte Apple ou Google ;
- arrêter le partage en couple : la copie chiffrée de ce téléphone est effacée du serveur ;
- désactiver les statistiques anonymes : Plus › Confidentialité ;
- nous écrire à discount421@outlook.fr pour toute question ou demande.

**Une limite, en toute honnêteté.** Nous n'avons ni compte, ni identifiant, ni moyen de relier les statistiques ou un partage à une personne. Nous ne pouvons donc pas retrouver « vos » statistiques pour vous les montrer ou les effacer (article 11 du RGPD). Pour le partage, l'outil le plus sûr est « Arrêter le partage » dans l'application.

**Comment exercer vos droits.**
- Écrivez à discount421@outlook.fr ou à 9B rue Antoine Durafour, 42420 Lorette, France.
- C'est gratuit.
- Nous répondons dans un délai d'un mois, de 30 jours au Québec, au Canada et en Australie, ou de 20 jours ouvrés en Nouvelle-Zélande. Ce délai peut être prolongé dans les cas prévus par la loi ; nous vous le dirons.
- Nous pouvons vous demander une information pour vérifier votre identité, seulement si c'est nécessaire.

### Union européenne et Espace économique européen (RGPD)

Vous avez le droit d'accès, de rectification, d'effacement, de limitation, d'opposition et de portabilité. Vous pouvez retirer votre consentement à tout moment.

Vous pouvez porter plainte auprès de l'autorité de protection des données de votre pays :

| Pays | Autorité | Site |
|---|---|---|
| France | CNIL | cnil.fr |
| Belgique | Autorité de protection des données | autoriteprotectiondonnees.be |
| Luxembourg | CNPD | cnpd.public.lu |
| Espagne | AEPD | aepd.es |
| Portugal | CNPD | cnpd.pt |
| Allemagne | autorité de protection des données de votre Land | bfdi.bund.de (liste des autorités) |
| Autriche | Datenschutzbehörde | dsb.gv.at |
| Italie | Garante per la protezione dei dati personali | garanteprivacy.it |
| Pays-Bas | Autoriteit Persoonsgegevens | autoriteitpersoonsgegevens.nl |
| Irlande | Data Protection Commission | dataprotection.ie |

L'éditeur étant établi en France, la CNIL est son autorité principale.

### Suisse (nLPD)

Vous avez le droit d'accès, de rectification, d'effacement et d'opposition, ainsi que le droit de recevoir vos données. Autorité : Préposé fédéral à la protection des données et à la transparence (PFPDT), edoeb.admin.ch.

### Royaume-Uni (UK GDPR)

Vous avez les mêmes droits que dans l'Union européenne. Autorité : Information Commissioner's Office (ICO), ico.org.uk.

### Québec (Loi 25)

- Vous avez le droit d'accès, de rectification et de retrait du consentement. Vous pouvez aussi demander à recevoir vos renseignements dans un format technologique structuré et couramment utilisé.
- Pour toute demande ou plainte : le Responsable de la protection des renseignements personnels, à discount421@outlook.fr.
- Vous pouvez aussi vous adresser à la Commission d'accès à l'information du Québec (CAI), cai.gouv.qc.ca.
- Confidentialité par défaut : les statistiques sont désactivées tant que vous ne les avez pas acceptées.

### Reste du Canada (LPRPDE)

Vous avez le droit d'accès et de rectification, et pouvez retirer votre consentement. Autorité : Commissariat à la protection de la vie privée du Canada, priv.gc.ca.

### Australie (Privacy Act 1988)

Vous pouvez demander l'accès à vos informations personnelles et leur correction, et retirer votre consentement. Autorité : Office of the Australian Information Commissioner (OAIC), oaic.gov.au.

### Nouvelle-Zélande (Privacy Act 2020)

Vous pouvez demander l'accès à vos informations personnelles et leur correction, et retirer votre consentement. Autorité : Office of the Privacy Commissioner, privacy.org.nz.

### Émirats arabes unis (décret-loi fédéral n° 45 de 2021)

Vous pouvez demander l'accès à vos données personnelles, leur correction ou leur effacement, et retirer votre consentement. Autorité : UAE Data Office (bureau des données des Émirats).

### Qatar (loi n° 13 de 2016)

Vous pouvez demander l'accès à vos données personnelles, leur correction ou leur effacement, et retirer votre consentement. Autorité : National Cyber Security Agency (agence nationale de cybersécurité), ncsa.gov.qa.

### Californie et autres États des États-Unis

- **Catégories collectées** : celles décrites au § 3 (statistiques anonymes si vous les acceptez, données techniques de connexion, données de partage chiffrées, e-mails d'assistance).
- **Tiers** qui peuvent les recevoir : les prestataires du § 5.
- **Examiner ou corriger vos informations** : il n'y a pas de compte. Vos données de chantier sont modifiables directement dans l'application. Pour le reste, écrivez à discount421@outlook.fr.
- **Signaux « Do Not Track »** : l'application et le site ne suivent pas les utilisateurs dans le temps ni d'un site ou d'une application à l'autre. Ils fonctionnent donc de la même façon, que votre navigateur ou votre appareil envoie ou non un signal « Do Not Track ».
- **Suivi par des tiers** : aucun tiers n'est autorisé à collecter, par l'application ou le site, des informations sur votre activité en ligne au fil du temps ou sur d'autres services.
- **Vente et partage** : nous ne vendons pas vos informations et nous ne les partageons pas à des fins de publicité ciblée.
- **Changements** : nous vous informons des changements de cette politique comme indiqué au § 10.
- Autorité : Procureur général de Californie (oag.ca.gov).

## 9. Enfants

L'application s'adresse aux adultes qui gèrent un chantier. Elle n'est pas conçue pour les enfants. Nous ne collectons sciemment aucune donnée sur eux.

## 10. Modifications de cette politique

- Nous pouvons modifier cette politique, par exemple quand l'application change.
- La date d'entrée en vigueur est indiquée en haut de la page.
- Pour un changement important, nous vous prévenons dans l'application avant qu'il s'applique.
- Si un nouveau traitement demande votre consentement, nous vous le demanderons d'abord.

## 11. Contact

- Responsable du traitement : l'éditeur désigné au point 1.
- Questions sur vos données : discount421@outlook.fr.
- Responsable de la protection des renseignements personnels : discount421@outlook.fr.
