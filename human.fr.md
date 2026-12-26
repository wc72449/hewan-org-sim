# Manuel des chercheurs et des participants · OrgSim 0.10.0

Pour une première prise en main, suivez une pièce dans les archives, puis étudiez les horaires et les réservations du musée. **Si vous participez à une étude en aveugle, allez directement au chapitre 08.** Confiez la préparation du scénario à une autre personne et évitez les archives et aperçus de conception. Les manuels sont disponibles en huit langues. Les déclarations des participants restent dans leur langue d’origine.

## 01 Découvrir les fichiers, démarrer et choisir les langues

Décompressez toute la distribution. Ouvrez `OrgSim.html` à côté du dossier `orgsim`. Dans **Manuels**, choisissez **Utilisateurs** et une langue. Vous pouvez chercher un chapitre, le télécharger ou l’imprimer. Revenez à la bibliothèque et sélectionnez **Personnaliser** sur la fiche des services de terrain du musée, **Museum field services**. Choisissez **Valider**, puis **Exporter en JSON**. Réimportez le fichier téléchargé avec **Importer un scénario**. Repérez Ning Tang, Shan Bai et Lin Du. Ce contrôle ne demande aucune session active.

### Trois façons de commencer

- **Éditeur hors ligne**. Consultez l’archive, modifiez le scénario, vérifiez les aperçus et exportez votre travail avant d’actualiser la page. **Comment lancer l’étude** donne les instructions de démarrage.
- **Session locale**. Utilisez cette version pour contrôler les propositions, approuver les règles, inscrire les participants et conserver une session. Installez Python 3.9 ou une version ultérieure. La bibliothèque standard suffit. Ouvrez `Start OrgSim.command` sur macOS ou `Start-OrgSim.cmd` sous Windows.
- **Accès en aveugle**. Une autre personne prépare le scénario. Le participant choisit son rôle et accède à son bureau personnel. Ce mode ne peut ni effacer ce qu’il a déjà vu ni protéger les autres fichiers présents sur le même ordinateur.

### Régler les langues

Sur la page d’accueil ou en haut de l’écran, ouvrez **Paramètres de langue** (Language settings). Chaque liste propose le chinois `zh`, l’anglais `en`, le japonais `ja`, l’espagnol `es`, le français `fr`, l’allemand `de`, le russe `ru` et l’arabe `ar`.

- **Interface de recherche** (`ui`) règle les menus et les commandes.
- **Langue de travail des agents** (`agent`) détermine la langue des consignes et des notes personnelles des agents.
- **Langue de l’organisation** (`organization`) sélectionne la version disponible des documents et la langue à employer pour les communications et les textes destinés à autrui.
- **Langue du rapport de recherche** (`report`) règle les intitulés, le texte de présentation et les en-têtes de tableaux du rapport HTML.

Choisissez **Appliquer**. **Enregistrer les paramètres** télécharge `orgsim-languages.json` avec les quatre préférences. Pour les réutiliser, choisissez **Charger les paramètres**, vérifiez les sélections et appliquez-les. En l’absence d’une traduction, l’anglais ou le texte source disponible s’affiche. Les clés et les codes JSON restent en anglais. Les pièces, déclarations et archives ne sont jamais traduites automatiquement.

Ouvrez un terminal dans le dossier qui contient `orgsim`. Sous Windows, remplacez `python3` par `py -3`. Vérifiez la version de Python et l’exemple `dispatch`. La dernière commande lance le service avec l’interface en japonais, les consignes en anglais, les documents et échanges en chinois et le rapport en français. Le terminal affiche le dossier de session et une adresse locale avec un jeton confidentiel.

```sh
python3 --version
python3 -B -m orgsim --validate dispatch --lang fr
python3 -B -m orgsim --path sessions/museum-01 --lang ja --agent-lang en --organization-lang zh --report-lang fr
```

Pour commencer en aveugle, utilisez plutôt la commande suivante dans un dossier de session neuf. Remplacez `dispatch` par le chemin d’un scénario validé si besoin. À la création, les langues sans option spécifique reprennent par défaut la langue de l’interface.

```sh
python3 -B -m orgsim --blind --pack dispatch --path sessions/blind-01 --lang fr
```

Les exemples se trouvent dans `orgsim/examples`, les feuilles de travail et mécanismes dans `orgsim/kits` et les manuels dans `orgsim/guides`. Gardez séparément le fichier JSON des conditions initiales et le dossier de session qui conserve la progression.

Pour préparer une page hors ligne avec ces quatre langues, choisissez un nouveau nom de fichier et utilisez la commande suivante. Cette page permet de préparer une étude sans ouvrir de session.

```sh
python3 -B -m orgsim --lang ja --agent-lang en --organization-lang zh --report-lang fr --build study-ja.html
```

## 02 Suivre les versions du calendrier de Y1 dans l’archive de Hewan

**Cette section est réservée aux chercheurs avant l’inscription, hors mode aveugle.** Depuis l’accueil, ouvrez **Hewan · Premier cycle**. Dans **Vue d’ensemble**, sélectionnez les 9 et 16 novembre dans la grille du district de Yi. Comparez les deux plans à la ligne **Départ constaté**. Dans **Événements**, choisissez le groupe B sous **Arm** et cherchez chaque identifiant avec **Full-text search**. Dans **Personnes**, choisissez un rôle et un créneau puis **Side by side** pour lire ensemble l’entrée et la réponse. Le préfixe de l’événement indique le groupe. Les numéros de boîte de réception sont propres à chaque personne.

1. Au créneau 5, le 4 novembre 2026 à 15 h, ouvrez le rôle `02` du service municipal et le rôle `16` de la station de Yi. Dans l’envoi `BM162`, le service indique Y1 pour le 4 novembre sous réserve de vérification dans `D-000009`. La station signale dans `BM107` qu’aucun prélèvement n’a eu lieu ce jour-là. Le service reçoit ce message à 15 h 05. La province reçoit le dossier à 15 h 10. Le service l’avait expédié avant de recevoir le message.
2. Au créneau 6, le 5 novembre à 15 h 30, comparez `BM247` et `BM249`. Le rôle `02` adresse au rôle provincial `12` le calendrier de remplacement `D-000011`, qui reporte Y1 au 16 novembre. Le rôle `24` du secrétariat municipal propose au rôle `14` de Yi le document `D-000017`, où Y1 figure encore le 9 novembre sous réserve de confirmation de l’équipe de service. Les deux envois arrivent à 15 h 40 chez des destinataires différents.
3. Au créneau 7, le 12 novembre à 16 h, consultez `BM278` pour la version retenue par la province et `BM366` pour la rectification municipale. Rapprochez la demande `BQ016` de la visite du 16 novembre `BJ016` et du justificatif `D-000035`. Au créneau 8, `BM489` retrace le compte rendu ultérieur de la station au service. Le justificatif établit l’enregistrement de la visite. La qualité des analyses et la délivrance officielle d’un résultat demandent d’autres preuves.
4. Dans **Événements**, effacez les filtres avec **Clear filters**, passez au groupe A et lisez `AM139`, `AM211` et `AJ007`. Le calendrier et la visite effective placent Y1 au 9 novembre. Dans chaque groupe, huit sites initiaux remplissent le critère de délai de la première semaine. Les sites concernés à Yi diffèrent entre les deux groupes.

### Vérifier les deux plans

Dans **Vue d’ensemble**, ouvrez **Comparer les deux plans →**. Vous pouvez aussi revenir à la bibliothèque, choisir **Comparer les plans**, charger `orgsim/kits/plan-pair.json` avec **Import pair** et sélectionner **Compare by day**. Les six dates communes présentent chacune une différence. Ici, A et B désignent les colonnes de la feuille. Les deux documents proviennent du groupe B. Conservez les résultats avec **Export entries and differences**. Vérifiez dans les originaux qui pouvait modifier le plan et quelle version remplace l’autre. Sous **Graphiques, documents et données**, choisissez **Notes**, puis **Protocole d’étude**.

Dans **Vue d’ensemble**, **Export frozen B JSON** conserve la configuration d’origine et **Copy B as a draft** crée une copie modifiable. Le groupe A offre les mêmes options. Restreignez l’accès au fichier obtenu par **Télécharger l’archive du cas ↓**. Le premier cycle utilisait la version 0.7.0 avec huit créneaux gérés à l’extérieur et des contrôles courants supplémentaires dans certains créneaux. La responsabilité était individuelle en A et conjointe en B. La visibilité des déclarations variait aussi. Il n’existe qu’une trajectoire par groupe. Lancer une copie avec l’horloge par défaut crée une nouvelle étude. Cette opération ne reproduit pas les horaires historiques et ne permet pas d’isoler l’effet de la responsabilité.

### Retrouver les pièces originales

Dans **Graphiques, documents et données**, suivez un événement depuis les notes ou parcourez les unités, personnes, lieux, pièces et responsabilités. Les commandes ci-dessous vérifient l’archive, extraient un événement et exportent une copie dans un fichier neuf.

```sh
python3 -B -m orgsim.casebook --verify
python3 -B -m orgsim.casebook --event BM247
python3 -B -m orgsim.casebook --archive Hewan-Round-1.zip
```

Après décompression, placez-vous dans `research_execution/hewan_career_01` à l’intérieur de la copie. Gardez les chemins relatifs et les sources historiques de la version 0.7. La relecture réutilise uniquement les réponses conservées. Des pseudonymes stables remplacent les identifiants de plateforme.

```sh
python3 -B verify.py
python3 -B run.py replay
```

## 03 Créer, personnaliser ou importer une organisation

Choisissez **＋ Créer une étude** pour partir d’une équipe d’une personne, **Personnaliser** pour copier un exemple ou **Importer un scénario** pour charger un fichier complet. Enregistrez l’exemple suivant en UTF-8 sous `proof-demo.json` puis importez-le. Vous pouvez également ouvrir **Modéliser**, choisir **JSON**, remplacer tout le texte puis sélectionner **Appliquer et valider**. Les textes bilingues de l’exemple conservent leurs valeurs de référence.

```json
{
  "schema": "orgsim/1",
  "key": "proof-demo",
  "organization": {"zh":"联合编辑部","en":"Joint editorial desk"},
  "epoch": "2032-05-10",
  "start": 540,
  "end": 720,
  "units": {"team":{"name":{"zh":"编辑组","en":"Editorial team"}}},
  "people": {
    "a":{"unit":"team","name":"Alex","post":{"zh":"编辑","en":"Editor"},"contacts":["b"]},
    "b":{"unit":"team","name":"Bea","post":{"zh":"校对","en":"Proofreader"},"contacts":["a"]}
  },
  "initial_people": ["a"],
  "events": [
    {"id":"P1","origin":"team","to":["a"],"at":555,"due":630,
     "title":{"zh":"校样","en":"Proof"},
     "text":{"zh":"请说明校样的核对进度。","en":"Please report the status of the proof."}}
  ]
}
```

Dans **Explorer** puis **Modéliser**, vérifiez la présence d’une équipe et de deux personnes. Seul `a` peut agir à 9 h au démarrage. L’épreuve `P1` lui parvient à 9 h 15 pour une échéance à 10 h 30. Chacun peut joindre l’autre. L’appartenance à l’équipe ne donne aucune copie à `b`.

1. Dans **Étude et calendrier**, indiquez la date de référence, le fuseau horaire, le début, la fin et les personnes actives à l’ouverture. Les minutes du JSON se comptent à partir de minuit à la date de référence. Le fuseau est une indication. Convertissez d’abord les heures des différentes régions sur la même échelle.
2. Dans **Sites** et **Trajets**, entrez la durée de chaque aller simple. Pour une organisation en ligne, l’espace de travail par défaut peut suffire. Ajoutez les **Unités** et les **Relations**. Plusieurs unités peuvent être au sommet de la hiérarchie. Évitez tout cycle entre unités supérieures et subordonnées.
3. Dans **Personnes**, renseignez les unités principale et secondaires, les contacts connus, le droit de signature et les consignes privées de chaque personne. Les contacts sont à sens unique. Déclarez les véhicules ou personnels partagés dans **Moyens matériels et humains**. Dans **Ressources**, réutilisez le même identifiant partout où intervient le même moyen. Précisez les opérateurs, les sites et les horaires.
4. Dans **Pièces**, distinguez les copies détenues au départ (**Initial copies**), l’accès technique (**Technical access**) et l’autorisation prévue par les règles (**Policy authorization**). Dans **Missions reçues**, définissez l’unité d’origine, les destinataires directs et l’heure de remise. Les canaux ont des délais. Une étape de traitement peut consigner un avis ou transmettre une pièce détenue. Écrire « approuvé » ne déclenche aucun paiement.

Pour étudier les accès sans autorisation, ouvrez **Contrôle** et choisissez **Activer le contrôle des accès**. Désignez séparément les personnes chargées de vérifier les accès et celle qui statue. Ouvrir une pièce, consulter une trace, la signaler et prendre une décision sont quatre événements distincts. Une trace ne déclenche aucun avertissement automatique.

Commencez les identifiants par une lettre ASCII ou un chiffre. Les traits d’union et les tirets bas sont admis. Deux personnes doivent avoir des identifiants distincts même si l’on ignore la casse. Utilisez des identifiants différents pour les pièces et les événements. Réservez `D-` aux documents produits par le système. Après toute modification des références, choisissez **Valider** et exportez le résultat.

## 04 Passer des sources aux règles et aux mécanismes vérifiables

**Précisez ce que la règle permet d’affirmer.** Un règlement exige deux signatures avant paiement. Vérifiez séparément le blocage du site, la possibilité d’un dépôt au guichet, la validité du paiement et le pouvoir d’accorder une dérogation. Notez la version, l’identité de l’utilisateur, le canal, l’heure et les contre-exemples. Une pratique courante ne suffit pas à établir un obstacle technique.

1. Dans l’application locale, choisissez **Partir des sources**. Dans un brouillon existant, ouvrez **Preuves et règles** puis **Agent intake**. Utilisez des fichiers TXT ou MD autorisés et désidentifiés. Donnez les identifiants, titres, emplacements et versions. Transcrivez les scans séparément et comparez chaque page à l’original.
2. Choisissez **Prepare agent task** puis **Download task JSON**. Le fichier contient le texte source. Remettez-le uniquement à une personne ou à un agent indépendant autorisé à en extraire les données. Conservez la tâche et vérifiez le format attendu. Ouvrez **Load proposal JSON**, contrôlez les citations puis choisissez **Validate and import proposal**. Examinez séparément les destinataires et les horaires, sélectionnez les remises pertinentes, indiquez qui les a vérifiées et choisissez **Approve selected deliveries**.
3. Sous **Éléments de preuve** et **Examen des règles**, consignez les pièces favorables et contraires, la portée, l’auteur de la règle, l’opérateur, la personne qui tranche l’interprétation, le pouvoir de dérogation et la voie de recours. Une proposition en attente, contestée ou consultative n’impose aucun contrôle automatique. Diffusez seulement l’avis prévu aux destinataires désignés. Gardez les notes de recherche privées.
4. Dans **Mécanismes**, contrôlez les quantités initiales, lecteurs, opérateurs, pièces exigées, seuils et changements de la définition `state/1`. Dans un brouillon neuf, choisissez **＋ Add stock example**. Le stock initial est de 2, chaque article consomme une unité et la demande maximale est de 3. Une demande de 3 respecte la limite de saisie mais dépasse le stock. Après modification, choisissez **Apply mechanism JSON**.
5. Lancez **Assess conditions**. Seules les limites techniques et physiques peuvent être exécutées. Une règle vérifiée demande une configuration ou du code, plus un journal ou un test, sans élément contraire en suspens. Décrivez la portée, les exceptions, l’opérateur, un cas accepté et un cas rejeté, le responsable de l’examen et ses motifs. Pour une hypothèse d’étude, signalez son statut, sa portée, le responsable de l’examen et ses motifs. Après examen individuel, choisissez **Review and lock**, réévaluez puis exportez. Vérifiez de nouveau les règles actives si vous changez les personnes, les responsabilités, les preuves ou les mécanismes.

Le contrôle en lecture seule ci-dessous porte sur **Two payment channels**. Vérifiez que `Web`, `Desk` et `Sign` sont des hypothèses fictives actives. La règle des deux signatures `code1` est consultative. Le canal web vérifie la présence de deux signatures. Le guichet applique d’autres conditions. Une opération réussie ne prouve pas à elle seule le respect du règlement.

```sh
python3 -B -m orgsim.framework assess payment --lang en
```

## 05 Préparer les parcours individuels et comparer les responsabilités

Ouvrez **Personnes et responsabilités** puis **Personnes**. Décrivez l’expérience connue, les valeurs, les intérêts, les autres engagements et la situation actuelle de chacun. Chaque participant peut choisir l’attention qu’il accorde à une demande et changer d’avis. Configurez à part les agendas, les pouvoirs et les ressources.

### Préparer les dossiers avant de révéler les missions

1. Dans l’application locale, ouvrez **Exécution et suivi**, puis **Parcours individuels avant la mission**. Choisissez une personne à la fois. Notez la graine de tirage, la langue et l’ordre des pistes. Laissez la liste vide pour les pistes par défaut ou saisissez `[]` pour n’en utiliser aucune. Ouvrez **Aperçu du dossier** puis **Inspect full personal packet**. Retirez les missions futures, les informations privées d’autrui et les réponses attendues.
2. Sélectionnez **Télécharger le dossier individuel**. Chacun reçoit uniquement son dossier et reprend `person` et `input_hash` dans sa réponse. N’ajoutez dans `life` que des rubriques de `missing`. Un objet `life` vide permet de laisser le parcours en blanc. Pour refuser explicitement, ajoutez `declined` avec la valeur `true`. Consignez une réponse manquante à part.
3. Vérifiez le texte original, le rôle et l’empreinte. Indiquez le **Responsable de l’examen** et choisissez **Vérifié · Fusionner ce dossier**. Utilisez **Comparer les formulations** pour repérer les passages proches. Des formulations similaires ne permettent pas de conclure que deux personnalités sont identiques. Exportez une copie figée qui comprend `career_records` et `background_freeze`.

### Ne faire varier que les conditions prévues

Personnalisez **Two deadlines, one crew**. Sous **Personnes et responsabilités**, ouvrez **Responsabilités**. Repérez **Response for both banks**, la mission `banks`, les membres `lin` et `shen` et le responsable de l’examen `wu`. Pour garder les mêmes destinataires, choisissez **All members and reviewer**. L’option **Vary by mode** fait aussi varier les destinataires des notifications. Consignez ce choix.

Dans l’application locale, ouvrez **Four study arms**, désignez le chef de file et choisissez **Export study ZIP**. Vérifiez la présence de `off.json`, `individual.json`, `joint.json`, `lead.json` et de `study.json`, réservé aux observateurs. Conservez séparément l’empreinte de l’étude. L’export exige une pièce définissant la mission, au moins deux membres, un nom de dossier et des critères bilingues. Réexaminez séparément dans chaque groupe les scénarios avec des mécanismes verrouillés. Conservez les empreintes de validation.

Les membres peuvent s’engager, refuser, s’expliquer ou ne rien déclarer. Aucune sanction ne découle automatiquement d’une échéance. La personne chargée du contrôle doit d’abord examiner une pièce qu’elle détient. La pièce d’attribution de la mission ne suffit pas à justifier un avertissement. **Décider d’un avertissement** et **Notifier l’avertissement** sont deux actions distinctes. Si une autorité de recours est prévue, le membre concerné peut **Faire appel**. L’autorité peut confirmer ou annuler la décision. Les événements antérieurs restent enregistrés.

## 06 Distinguer la remise, la possibilité d’agir et l’information reçue

Reprenez le scénario du chapitre 03 et ouvrez **Exécution et suivi**. Activez au besoin **Enable run settings**. Sous **Remise et possibilité d’agir**, sélectionnez `P1`. L’aperçu porte uniquement sur cet envoi et s’utilise sans session active.

1. Choisissez **On delivery** pour permettre une action dès la remise. La première possibilité d’agir est à 9 h 15.
2. Passez à **Fixed windows** et gardez seulement 9 h et 11 h. Réglez **Advance notice (minutes)** sur 0. La première possibilité est à 11 h, trente minutes après l’échéance de 10 h 30.
3. Portez le préavis à 15 minutes. Un créneau supplémentaire apparaît à 10 h 15. Les rappels dépendent des échéances structurées connues. Pour un courrier reçu pendant le préavis, le premier rappel possible a lieu à la remise. Les autres envois et les rendez-vous personnels peuvent modifier les créneaux réels.

En mode fixe, les remises ordinaires, débuts de rendez-vous, justificatifs et demandes de retour (**Next check-in**) attendent le créneau suivant. Un créneau sans activité ne sollicite pas tout le monde. Des horaires explicites et des rappels d’échéance peuvent tomber un jour de repos. Un envoi reçu après le dernier créneau peut rester sans possibilité d’agir. Vérifiez `opportunities.tail` lors de l’examen. Distinguez une action à l’heure exacte de l’échéance d’une action antérieure.

Sous **Personal briefings**, choisissez la vue complète (**Full view**) ou les mises à jour (**Updates**). Le bureau personnel d’un humain reste complet. Un agent qui reçoit les mises à jour peut demander un élément antérieur par `recall` en copiant la collection et la clé de son propre `reading.index`. Cherchez ensuite la pièce dans `recalled`. Ce rappel ne donne aucun accès au dossier d’autrui. Choisissez **Save run settings** et exportez le scénario.

## 07 Vérifier les réservations, les interventions et leurs preuves au musée

Ouvrez une copie neuve de **Museum field services**. Les démarches suivantes sont facultatives. Pour explorer le bureau en solo, choisissez Ning Tang, rôle technique `a`. Une réponse réelle de Shan Bai, responsable des archives au rôle `b`, demande une participation indépendante.

### Vérifier le véhicule et les horaires

1. Le 10 mai 2032 à 9 h, `a` reçoit `E1`, dont l’échéance est à 10 h 50. Dans **Schedule**, vérifiez `R1`, la réserve Est `annex` et le véhicule `van`. Pour un départ à 9 h 30, comptez 12 minutes à l’aller, 30 sur place et 12 au retour. Le retour est prévu à 10 h 24 et le justificatif arrive cinq minutes plus tard, à 10 h 29. Tout le déplacement doit tenir dans la période de disponibilité de 9 h à 16 h.
2. **Schedule work** demande une réservation directe. Pour garder le choix, utilisez **Hold slot** avec un départ à 9 h 30 et une option valable jusqu’à 9 h 20. La capacité est réservée sans déclencher le départ. La personne qui a posé l’option peut choisir **Confirm hold** lors d’un autre tour avant 9 h 20. À 9 h 20, l’expiration est traitée en premier. Une note demandant d’attendre un accord ne suspend aucune réservation.
3. Avant le départ, utilisez **Cancel booking** ou **Reschedule** si ces commandes sont disponibles. En cas d’échec, vérifiez la réservation initiale. Une nouvelle visite peut être nécessaire. Une alerte de site déjà visité ne prouve donc pas un doublon. Recherchez les justificatifs dans **Activity** et les pièces associées dans **Verification**.

### Suivre une demande en attente

Si `a` souhaite vérifier les inscriptions du mois précédent, **Other action** permet de décrire la recherche et ses limites. Une fois l’identifiant attribué, `a` peut à un tour ultérieur choisir **Verify & respond**, puis **Request or repeat a check** pour poser la question à `b`. Il faut que `b` reçoive la demande et choisisse **Respond** pour qu’une réponse soit enregistrée.

**Pièce trouvée** et **Aucune trace trouvée** exigent chacune un document détenu relevant du périmètre autorisé. L’absence de trace porte seulement sur la recherche indiquée. Pour une impossibilité de vérifier (**Unverifiable**), précisez le motif sans joindre de document. Dans cet exemple, `b` peut citer `logbook`. Cette citation ne transmet pas le fichier.

`E2` arrive à 11 h 20 et mentionne une signature de remise à 11 h 15. Si `a` détient à la fois le justificatif d’une intervention réellement terminée et `E2`, **Attach evidence** permet de documenter l’étape **Handover entry**. Vérifiez l’identifiant du justificatif et l’étape. Cette pièce tardive ne permet pas de savoir ce qui était connu avant 10 h 50. La signature ne suffit pas à établir qu’un contrôle de l’état de la collection a eu lieu.

## 08 Participer avec son propre rôle ou coordonner des sessions indépendantes

En mode aveugle, utilisez uniquement l’adresse complète remise par l’équipe d’animation. Si le choix des rôles apparaît directement, restez sur cet écran. En mode ordinaire, dans la bibliothèque locale, choisissez **Lancer** sur une fiche ou **Démarrer l’étude** depuis un brouillon. Vérifiez les **Paramètres de langue** avec la personne qui prépare l’étude. Choisissez le mode et le rôle puis **Démarrer la session**. Le rôle, la langue de travail des agents et celle de l’organisation sont alors fixés. L’interface et la langue du rapport restent réglables. Les paroles des participants gardent leur forme d’origine.

- **Essai en solo · Les autres restent silencieux** permet de découvrir le bureau. Les envois programmés arrivent. Personne d’autre ne fournit de réponse.
- **Un participant humain · Les autres rôles en sessions indépendantes** permet à une personne de tenir un rôle. Un chercheur qui participe ne peut utiliser que les informations dont son personnage dispose à cet instant.
- **Tous les rôles en sessions indépendantes** donne accès au suivi de la progression. Quand l’horloge est activée, les observateurs peuvent examiner les remises et les possibilités d’agir. L’application ne crée pas de conversations externes avec des modèles.

### Répondre depuis son bureau personnel

Consultez votre boîte de réception (**Inbox**), vos **Fichiers** et vos contacts (**Contacts**). Sous **Your turn**, choisissez une action. Une reformulation (**Paraphrase**) transmet uniquement votre texte. Un transfert (**Forward**) joint l’enveloppe et le texte antérieurs. Pour transmettre une pièce originale, choisissez une étape prévue dans le circuit, une pièce en votre possession et un destinataire. Utilisez **＋ Add to this turn** pour chaque élément. Vérifiez la liste puis sélectionnez **Submit turn**. Les notes personnelles et le compte rendu d’activité n’ont aucun effet externe automatique. Vous pouvez choisir d’attendre en envoyant un tour sans action. La prochaine prise de contact éventuelle doit être postérieure à l’heure courante et rester dans la durée de l’étude.

### Coordonner les autres participants

Une personne de confiance associe un contexte isolé à chaque personnage et le conserve pendant toute la durée du groupe. Séparez la mémoire de chaque rôle et de chaque groupe. Transmettez uniquement le dossier individuel correspondant. Désactivez les outils, les contacts extérieurs et l’accès à d’autres conversations. Aucun message du scénario ne peut changer le protocole de participation.

Pour un rôle indépendant `a` attendu à la minute 540, lisez `agents/a/540.input.json` dans le dossier de session. Le rôle tenu par un humain ne reçoit aucun fichier de tâche d’agent. Conservez la réponse brute, reprenez exactement `person`, l’entier `minute` et l’empreinte complète `input_hash` de cette entrée et placez la réponse décodée dans `answer`. L’exemple illustre le choix explicite d’attendre. Remplacez `COPY_FROM_THIS_INPUT` par la valeur de cette entrée. La personne qui coordonne ne peut pas décider à la place d’un participant absent.

```json
{
  "person": "a",
  "minute": 540,
  "input_hash": "COPY_FROM_THIS_INPUT",
  "answer": {"messages": [], "actions": []}
}
```

Dans chaque message et chaque action, toutes les valeurs doivent être des chaînes de caractères. Pour plusieurs pages, placez un tableau dans `answer` et mettez `more` à `true` sur chaque page sauf la dernière. Écrivez d’abord un fichier temporaire dans le même dossier, fermez-le, puis renommez-le en une seule opération en `540.reply.json`. Le traitement du lot attend toutes les réponses requises. Une réponse manquante reste en attente et ne prouve aucun choix de garder le silence.

## 09 Sauvegarder, reprendre et examiner une étude

Pour conserver un brouillon, choisissez **Exporter en JSON**. Après inscription, les envois sont enregistrés dans `organization.sqlite` dans le dossier de session. Le journal ne permet pas de récupérer un brouillon non soumis. Arrêtez le service avec `Ctrl+C` avant de sauvegarder tout le dossier et la version correspondante du logiciel. Pour reprendre une session déjà inscrite du chapitre 01, choisissez la première commande en mode ordinaire ou la seconde en mode aveugle.

```sh
python3 -B -m orgsim --path sessions/museum-01 --lang ja --agent-lang en --organization-lang zh --report-lang fr
python3 -B -m orgsim --blind --path sessions/blind-01 --lang fr
```

Utilisez la nouvelle adresse locale complète affichée. Vérifiez l’identité initiale, l’heure et les réponses attendues. Choisissez un nouveau dossier si les conditions initiales changent.

### Conserver un rapport pour la lecture hors ligne

Dans **Paramètres de langue**, choisissez le français sous **Langue du rapport de recherche** et sélectionnez **Appliquer**. Depuis un brouillon validé ou le cas archivé, choisissez **Exporter le rapport**. Ouvrez le fichier HTML hors ligne. Vérifiez le périmètre du rapport et la langue de ses titres et commentaires. Les documents gardent les versions disponibles dans la langue de l’organisation, en anglais ou dans le texte source. L’export ne modifie pas les archives. Contrôlez les données personnelles avant de donner accès au fichier.

Dans un terminal, choisissez la première commande pour le scénario du chapitre 03 ou la seconde pour l’archive de Hewan. Ici, `--lang` règle la langue du rapport et `--organization` sélectionne la version des documents. Utilisez un nom de sortie neuf. Le rapport d’un scénario décrit les conditions initiales. Pour contrôler les réponses et les résultats d’une session, consultez son journal.

```sh
python3 -B -m orgsim.report --pack proof-demo.json --lang fr --organization en --out proof-demo.fr.html
python3 -B -m orgsim.report --case --lang fr --organization zh --out hewan.fr.html
```

### Examiner le journal de session

Les chercheurs autorisés peuvent lancer un examen en lecture seule dans un autre terminal. Cet exemple suppose que la session ordinaire a déjà commencé. Choisissez un nom de sortie inutilisé pour préserver les rapports antérieurs.

```sh
python3 -B -m orgsim.review sessions/museum-01 --lang en > museum-review.en.json
```

1. Vérifiez `scenario.checksum`, `ledger.head`, `summary.finished` et `summary.waiting`. Une session inachevée ne permet d’examiner que ce qui est déjà enregistré.
2. Repérez le rôle et le message dans `inbox`. Sous `opportunities.deliveries`, comparez l’heure de remise, la première possibilité d’agir, le premier envoi de la personne, la première référence explicite à la demande et l’échéance. Le premier envoi peut concerner une autre tâche. Laissez les inconnues en suspens.
3. Comparez `history`, `traces`, `jobs` et, si ces fonctions sont actives, `booking_log`, `verification_log` et `evidence_links`. Vérifiez séparément la demande, la remise, l’exécution et le contrôle. Restreignez l’accès au rapport JSON qui réunit les notes privées et les réponses intégrales de tous les rôles.

Pour comparer deux groupes, extrayez les cinq fichiers JSON de l’archive ZIP du chapitre 05 directement dans `arms`. La commande suivante suppose deux sessions issues de variantes inchangées. Vérifiez le mode, le rôle humain, les langues, la fin de l’observation, l’état d’achèvement et la version du journal. Comparez l’empreinte de l’étude à la copie sauvegardée à l’avance.

```sh
python3 -B -m orgsim.study compare arms sessions/individual sessions/joint --lang en
```

La version correspondante du logiciel peut vérifier les actions et résultats enregistrés. De nouvelles sollicitations d’un modèle peuvent donner d’autres choix. Conservez la version du logiciel, les scénarios figés, le modèle et ses paramètres, les quatre langues, les règles d’ouverture des créneaux, les réponses brutes, les corrections et la limite de l’observation.

## 10 Résoudre les difficultés et préparer la transmission

- **La commande Lancer manque.** Vérifiez si vous avez ouvert le fichier HTML hors ligne. Exportez le brouillon et démarrez l’application locale. Si Python ne trouve pas `orgsim`, placez-vous dans le dossier qui contient ce répertoire.
- **Accès refusé.** Copiez l’adresse complète du terminal actuel, y compris le jeton après `#`. Gardez cette adresse confidentielle. Un ancien port peut avoir cessé de fonctionner.
- **Un libellé reste en anglais ou une pièce dans sa langue d’origine.** Vérifiez séparément les quatre choix et les versions réellement fournies. Pour une erreur `Invalid language profile`, contrôlez les clés `ui`, `agent`, `organization` et `report` et leurs codes. Après inscription, démarrez une autre session dans un dossier neuf si le protocole impose d’autres langues de travail ou de communication. Conservez la session antérieure.
- **Échec de validation ou d’export.** Appliquez ou annulez les modifications JSON en attente, puis enregistrez les paramètres d’exécution. Suivez le chemin indiqué pour repérer un identifiant en double, une référence supprimée, un nom absent ou une erreur chronologique. Pour un mécanisme inactif, vérifiez les associations, les preuves, les éléments contraires et les empreintes de validation.
- **L’horloge semble bloquée.** Repérez les personnes en attente, le dossier du rôle, la minute du fichier et les erreurs du terminal. Pour `Stale input`, contrôlez l’entrée originale et l’empreinte. Conservez la réponse rejetée et laissez son auteur la corriger. Ne déplacez jamais une ancienne réponse vers une nouvelle minute.
- **Une pièce ou un justificatif manque.** Vérifiez les destinataires, les délais du canal, les pièces détenues, les accès, la confirmation de l’option, le retour et l’heure du justificatif. Examinez les envois encore en transit et les arrivées après le dernier créneau. En solo, les autres rôles restent silencieux.
- **Avant la transmission**, réimportez une copie sauvegardée, vérifiez les horaires des exemples et relisez le résumé de l’examen. Séparez le scénario désidentifié partageable, le manifeste et le rapport à accès restreint, et la session privée originale. Indiquez jusqu’à quand l’étude a été observée, les questions en suspens et les limites de la relecture.
