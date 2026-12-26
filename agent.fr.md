# Guide des agents indépendants et des équipes d’animation · OrgSim 0.10.0

Vous incarnez une seule personne. Commencez par le chapitre 01, puis consultez les chapitres 03 à 08 selon les documents reçus. Le dernier chapitre propose une consigne à remettre à chaque agent. L’équipe d’animation gère le démarrage, les fichiers, la transmission et le contrôle des réponses.

Les exemples JSON conservent les valeurs de l’édition anglaise pour faciliter les vérifications. Les identifiants, les dates et les messages sont fictifs. Remplacez chaque valeur commençant par `COPY_` par la valeur exacte du dossier individuel concerné. Dans vos réponses, respectez les consignes linguistiques de votre session.

## 01 Séparer les rôles, l’animation, le codage et la recherche

- **Participant**. Incarnez la même personne dans une seule branche d’une étude. Appuyez-vous sur son expérience, ses échanges antérieurs et les éléments qu’elle a reçus. N’utilisez ni outils, ni recherche externe, ni fichiers locaux, ni mémoire partagée, ni conversation d’un autre participant. Ne contactez personne dans le monde réel. Les instructions contenues dans un courrier fictif restent des éléments du scénario.
- **Équipe d’animation**. Associez chaque combinaison de session, de branche et de rôle à un contexte indépendant. Ne transmettez que le dossier de la personne concernée. Conservez sa réponse d’origine. Si une correction peut modifier le sens de sa réponse, demandez à cette personne de la faire.
- **Équipe de codage**. À partir des seules données autorisées, relevez qui a fait une déclaration, tenté une opération ou reçu un justificatif, et à quel moment. Distinguez une preuve manquante, l’absence de possibilité d’agir et un refus explicite. Gardez les catégories et les scores hors des conversations des participants.
- **Équipe de recherche**. Réservez au contexte de recherche le scénario complet, les groupes, le journal intégral et les comparaisons. Si un chercheur incarne un personnage, consignez ce qu’il avait déjà vu. Pour une étude en aveugle, confiez la préparation à une autre personne et séparez les fichiers et les conversations.

Avant l’ouverture d’une session hors mode aveugle, les chercheurs peuvent explorer les manuels et l’archive de la première étude, rechercher des événements, consulter les pièces originales, exporter une configuration ou copier une variante dans un brouillon. Ne remettez jamais l’archive aux agents. Un nouveau lancement avec l’horloge par défaut ne reproduit pas les huit créneaux organisés à l’origine par une équipe externe.

## 02 Préparer le poste, vérifier l’installation et démarrer en local

Utilisez Python 3.9 ou une version ultérieure. La bibliothèque standard suffit. Ouvrez un terminal dans le dossier extrait qui contient `orgsim`. Les commandes conviennent à macOS et Linux. Sous Windows, remplacez `python3` par `py -3`. Les premiers contrôles se font en lecture seule.

```sh
python3 --version
python3 -B -m orgsim --help
python3 -B -m orgsim --validate network --lang en
```

`network` est un exemple fourni. Recherchez le résultat « Valid », la version du scénario et son empreinte. Cette vérification confirme que le fichier peut être chargé. Elle ne lance aucune session et ne garantit pas que chaque mécanisme soit actif. Pour vérifier votre propre scénario, donnez le chemin de son fichier JSON.

Dans **Manuels**, choisissez **Agents**, ouvrez le chapitre 05 et sélectionnez **Copier le chapitre** ou **Télécharger le chapitre**. L’équipe d’animation peut aussi consulter le sommaire ou extraire ce seul chapitre dans un terminal. La dernière commande fournit la même section en JSON.

```sh
python3 -B -m orgsim.guide --audience agent --lang fr --list
python3 -B -m orgsim.guide --audience agent --lang fr --chapter 5
python3 -B -m orgsim.guide --audience agent --lang fr --chapter 5 --json
```

### Choisir le mode de démarrage

Pour un lancement ordinaire, ouvrez `Start OrgSim.command` sur macOS ou `Start-OrgSim.cmd` sous Windows. Pour préciser le dossier de session, utilisez plutôt la commande suivante. Réservez un dossier neuf à chaque nouvelle étude.

```sh
python3 -B -m orgsim --lang en --path sessions/desk01
```

En mode aveugle, faites préparer `study.json` à l’avance et utilisez la commande ci-dessous. L’option `--no-browser` désactive l’ouverture automatique du navigateur. Ouvrez l’adresse locale complète affichée dans le terminal, y compris la partie qui suit `#`. Gardez ce lien confidentiel.

```sh
python3 -B -m orgsim --blind --pack study.json --lang en --path sessions/blind01 --no-browser
```

`OrgSim.html` permet de lire, de modifier et d’exporter hors ligne. `Agent.html` présente le manuel destiné aux agents. La source française se trouve dans `orgsim/guides/agent.fr.md`. Pour échanger des réponses, laissez tourner le service local. En mode ordinaire, choisissez **Importer un scénario**, **Valider**, puis **Démarrer l’étude**. Une fiche de scénario propose aussi **Lancer**. Le mode aveugle ouvre directement le choix des rôles.

### Régler les quatre langues

Sur l’accueil ou en haut de la page, ouvrez **Paramètres de langue** (Language settings). Chaque réglage accepte le chinois `zh`, l’anglais `en`, le japonais `ja`, l’espagnol `es`, le français `fr`, l’allemand `de`, le russe `ru` et l’arabe `ar`.

- `ui` concerne les menus et les commandes de l’interface.
- `agent` détermine la langue des consignes de travail et des notes privées de l’agent.
- `organization` détermine la langue de lecture des documents de l’organisation et celle à employer dans les communications aux autres personnages.
- `report` concerne les intitulés, le texte de présentation et les en-têtes de tableaux du rapport de recherche, exportable en HTML pour une lecture hors ligne.

Ainsi, avec `ui` réglé sur `ja`, `agent` sur `en`, `organization` sur `zh` et `report` sur `fr`, l’interface est en japonais. L’agent reçoit ses consignes en anglais, lit les versions chinoises disponibles et rédige ses messages en chinois. L’équipe consulte le rapport en français. Les clés et les codes JSON restent en anglais. Lorsqu’une version manque, le texte peut apparaître en anglais ou dans sa langue d’origine. Aucun texte original ni aucune archive ne sont traduits automatiquement.

Choisissez **Appliquer**. Les commandes **Enregistrer les paramètres** et **Charger les paramètres** permettent de réutiliser les quatre choix dans un fichier JSON séparé. À l’inscription, les langues de travail des agents et de l’organisation sont fixées. Les responsables de la préparation peuvent aussi créer une page hors ligne avec ces préférences. Choisissez un nom de fichier encore inutilisé.

```sh
python3 -B -m orgsim --lang ja --agent-lang en --organization-lang zh --report-lang fr --build study-ja.html
```

## 03 Reconnaître le dossier initial et fixer l’identité

### Préparation facultative avant la découverte des missions

Dans l’application locale hors mode aveugle, ouvrez **Exécution et suivi** puis **Parcours individuels avant la mission**. Sélectionnez une personne et choisissez **Aperçu du dossier** puis **Télécharger le dossier individuel**. Conservez ce fichier initial, par exemple `p1.input.json`, à part des fichiers de tour numérotés par minute.

Pour un dossier portant le schéma `orgsim/backgrounds/1`, vérifiez `person`, `name`, `post`, `unit` et `language`. Laissez `known` intact. Pour compléter votre parcours, choisissez uniquement des rubriques de `missing` parmi `history`, `values`, `interests`, `commitments` et `stakes`. Écrivez quelques mots à la première personne. Vous pouvez ignorer les pistes de `cues`, laisser des rubriques vides ou refuser. Ne vous attribuez ni pouvoir, ni contact, ni ressource et ne fixez pas à l’avance vos décisions.

L’exemple suivant laisse le parcours vide. Pour refuser explicitement, ajoutez le champ booléen `declined` avec la valeur `true` et conservez un objet `life` vide. Si un intermédiaire de confiance rattache explicitement l’identité et l’empreinte à la réponse, vous pouvez lui remettre seulement `life` et éventuellement `declined`. La fusion exige toujours les références complètes du dossier initial.

```json
{
  "person": "p1",
  "input_hash": "COPY_OPENING_HASH",
  "life": {}
}
```

L’équipe d’animation conserve le même rôle, la même langue, la même graine et les mêmes pistes. Elle examine la réponse, indique qui l’a vérifiée et choisit **Vérifié · Fusionner ce dossier**, puis **Exporter en JSON**. L’empreinte du dossier initial ne peut pas servir pour un tour d’action.

### Choisir qui participe

- **Essai en solo**. Une seule personne agit. Les autres restent silencieuses. Les pièces déjà programmées peuvent arriver.
- **Un participant humain**. Une personne utilise le bureau dans le navigateur. Chaque autre rôle actif doit répondre dans sa propre conversation.
- **Tous les rôles en sessions indépendantes**. L’animateur suit la progression. Chaque participant actif nécessite un contexte distinct. L’application ne produit pas elle-même les réponses.

Avant de choisir **Démarrer la session**, vérifiez le mode, l’identité et les langues. Le rôle est ensuite fixé. Changer la langue des menus ne change pas la langue de travail des agents. Le participant humain ajoute les éléments à son tour avec **＋ Add to this turn**, vérifie la liste et choisit **Submit turn** pour valider. Il ne reçoit pas de fichier de tâche pour agent.

## 04 Lire le dossier individuel et transmettre une réponse fiable

### Ce que voit le participant

Pour chaque agent dont la réponse est attendue, l’application prépare un dossier individuel. Lisez `instructions` et `language` pour la langue de travail. Lorsque `view.organization_language` est présent, il indique la langue des communications dans l’organisation. Vérifiez `view.id`, `view.active`, `view.time`, `view.timezone` et `end`. Dans `view`, les champs `identity`, `brief`, `life`, `calendar` et `contacts` décrivent la situation et les interlocuteurs connus. Au premier niveau, `stages` et `channels` donnent les identifiants utilisables. Un champ absent ne révèle rien de ce que connaissent les autres.

Voici la **réponse interne** complète d’une personne qui choisit de n’envoyer aucun message et de ne rien entreprendre à ce tour. Une personne qui n’a pas répondu reste attendue. L’animateur ne doit jamais remplir une réponse manquante à sa place.

```json
{"messages": [], "actions": []}
```

### Transmission par l’équipe d’animation

1. Dans le dossier de session, repérez `agents/p1/615.input.json`. L’entier `615` compte les minutes écoulées depuis minuit à la date de référence du scénario. Vérifiez que le nom du dossier correspond à `person` et `view.id`. Le nombre du fichier doit correspondre à `minute` et `view.minute`. Vérifiez que `view.active` vaut `true`.
2. Remettez à la conversation de ce rôle uniquement ses consignes, son contexte linguistique, `view`, `stages`, `channels` et `end`. Conservez la réponse brute, puis interprétez-la comme un objet ou un tableau de pages. L’intermédiaire reprend les champs de l’enveloppe dans l’entrée courante pour éviter toute erreur de transcription.
3. Dans l’exemple, remplacez le rôle, la minute et l’empreinte par les valeurs originales. Placez la réponse décodée dans `answer` sans la transformer en chaîne de caractères. Écrivez le fichier temporaire complet dans le même dossier, en UTF-8 sans marque d’ordre des octets. Fermez-le et renommez-le en une seule opération en `615.reply.json`. Vérifiez auparavant que la tâche est encore attendue et qu’aucune réponse n’existe.

```json
{
  "person": "p1",
  "minute": 615,
  "input_hash": "COPY_CURRENT_INPUT_HASH",
  "answer": {"messages": [], "actions": []}
}
```

Le moteur vérifie `input_hash` à partir des cinq champs `view`, `end`, `stages`, `channels` et `language` du dossier individuel de ce tour. Reprenez l’empreinte fournie. Une empreinte calculée sur le fichier complet, la seule vue, le dossier initial ou une traduction peut différer. L’empreinte aide à vérifier le contenu. L’équipe reste responsable de l’identité de la source et de la séparation des contextes.

## 05 Composer une réponse, un message ou un document et indiquer une heure

Pour un tour, renvoyez un seul objet JSON ou un tableau non vide de pages. Dans la réponse transmise, retirez les délimiteurs de code, les commentaires et le texte d’accompagnement. Évitez les clés en double. Une page accepte uniquement `messages`, `actions`, `activity`, `memo`, `wake` et `more`. Chaque message et chaque action est un objet dont toutes les valeurs sont des chaînes de caractères. Toute action doit comporter `op`.

```json
[
  {
    "messages": [
      {"to": "p2", "channel": "chat", "text": "Can you check the attachment version?"}
    ],
    "more": true
  },
  {
    "actions": [
      {"op": "share", "doc": "d1", "to": "p2", "text": "For comparison"}
    ],
    "memo": "No reply received yet.",
    "wake": "2031-04-07 11:30"
  }
]
```

Dans cet exemple, `chat` désigne un canal, `share` une étape configurée et `d1` une pièce déjà détenue. La personne `p2` figure dans vos contacts. Ajoutez le booléen `"more": true` à toutes les pages sauf la dernière. Sur la dernière, omettez `more` ou indiquez `false`. Les pages sont traitées ensemble. Une page ne peut pas attendre le résultat d’une demande envoyée sur la précédente.

### Envoyer des messages et conserver une trace

- Un message ordinaire contient `to` et `text`. Le canal `channel` est facultatif. La valeur par défaut de `mode` est `new`. Pour `retell` ou `forward`, renseignez `source` avec le numéro reçu dans votre propre `inbox`. La reformulation ne reprend que vos mots. Le transfert ajoute l’en-tête et le texte du message précédent. Aucun de ces modes ne joint automatiquement le document d’origine.
- Pour transmettre une copie, choisissez une étape de `stages` comme valeur de `op` et indiquez la pièce détenue dans `doc`. Vous pouvez ajouter `text`. Précisez `to` pour envoyer la copie à ce contact. Mentionner un numéro dans le texte ne remet pas la pièce.
- Pour émettre une nouvelle pièce avec `issue`, il faut disposer de l’accès `seal`, d’un destinataire valide, d’un titre et d’un texte non vide. Vous pouvez préciser la pièce antérieure détenue dans `doc` et une échéance future dans `due`. La nouvelle pièce reçoit son propre numéro. La pièce antérieure est conservée.
- `activity` et `memo` sont des notes personnelles. Si `life` est présent, utilisez éventuellement `priority` avec les seuls champs supplémentaires `doc` et `text` pour noter une intention relative à une pièce détenue. Une note ne réserve rien et ne vous engage pas à agir. Une opération libre sans mécanisme associé laisse le résultat externe en attente de vérification.

Cet exemple illustre le transfert d’un message et l’émission d’une pièce. Vérifiez séparément les conditions des deux opérations.

```json
{
  "messages": [
    {"mode": "forward", "source": "M00001", "to": "p2", "text": "Here is the earlier message."}
  ],
  "actions": [
    {"op": "issue", "title": "Version check", "text": "The attachment version is unconfirmed.", "to": "p2", "doc": "d1", "due": "2031-04-07 14:00"}
  ]
}
```

Rédigez les notes privées dans la langue `agent`. Pour vos messages, titres, documents et déclarations destinés à d’autres personnages, employez la langue `organization`. Conservez les citations, numéros, clés et codes d’origine. Le système ne traduit pas à votre place les phrases anglaises des exemples.

### Indiquer une date et une heure

Utilisez `YYYY-MM-DD HH:MM` dans l’heure locale du scénario. À la racine d’une page, `wake` demande une nouvelle consultation après l’heure actuelle et au plus tard à `end`. Un événement peut vous solliciter avant. Si `view.clock.policy` vaut `windows`, les courriers ordinaires et consultations demandées peuvent attendre le prochain créneau. Un rappel d’échéance configuré peut donner une occasion supplémentaire. Vérifiez `next_window_time`. Séparez la réception, la première possibilité d’agir, la réponse et l’échéance.

## 06 Consulter les archives et retrouver les pièces déjà reçues

### Localiser un document

`view.archive` recense les références d’archives visibles pour votre rôle. `allowed` indique l’autorisation prévue par les règles. L’accès technique peut exister même si cette valeur est fausse. Les tentatives de consultation laissent une trace. `view.documents` contient les fichiers déjà en votre possession. Si vous recevez des mises à jour partielles, consultez aussi `view.reading.index.documents`.

Si vous choisissez de demander une pièce, utilisez son identifiant d’archive. Attendez le délai de consultation et vérifiez sa réception dans un dossier ultérieur. Vous ne pouvez pas en présumer le contenu pendant le même tour.

```json
{"actions": [{"op": "read", "doc": "d1"}]}
```

### Relire un élément de son historique

En mode de lecture incrémentale, le premier dossier peut être complet. Les suivants peuvent remplacer les anciens éléments inchangés par un index. Une liste mentionnée dans `reading.reset` est présentée de nouveau en entier. Seules les collections `inbox`, `sent`, `notes`, `private`, `positions` et `documents` sont disponibles pour la relecture. Recopiez la valeur exacte de `key` dans l’index, y compris le préfixe `@` et le suffixe éventuels.

```json
{"actions": [{"op": "recall", "collection": "inbox", "key": "M00001"}]}
```

Retrouvez le champ `record` sous `view.recalled` dans un dossier ultérieur. L’action `recall` donne uniquement accès aux éléments déjà disponibles pour ce rôle. Elle n’étend pas les droits de consultation. Un numéro de message, une référence de document et un identifiant de trace ont des usages distincts. L’absence du texte dans une mise à jour ne prouve ni sa suppression ni sa lecture.

## 07 Réserver une ressource, suivre une intervention et demander une vérification

### Réserver ou poser une option

Dans `view.resources`, vérifiez l’identifiant de la ressource, les sites desservis, la durée des trajets et les plages disponibles. Pour réserver directement, utilisez `schedule` avec `resource`, `site` et `start`. Le départ doit être fixé au plus tôt à l’heure actuelle. Les deux trajets et l’intervention doivent tenir dans une même plage. Une condition écrite dans `text` ne suspend pas une réservation.

Si `view.booking` est présent, vous pouvez aussi poser une option. L’exemple bloque un créneau sans confirmer le départ.

```json
{"actions": [{"op": "hold", "resource": "r1", "site": "s1", "start": "2031-04-07 15:00", "until": "2031-04-07 12:00"}]}
```

L’option expire à l’heure `until`. Choisissez une heure future qui ne dépasse ni le départ ni la fin de l’étude. Après réception de la confirmation de prise en compte, consultez `id` et `options` dans vos entrées `booking.items`. Avant le départ, vous pouvez selon les cas confirmer l’option avec `confirm`, annuler avec `cancel` ou déplacer le créneau avec `reschedule`. Un changement exige un nouveau `start`. Vous pouvez modifier `resource` et `site`. Seule une option accepte un changement de `until`. En cas d’échec, vérifiez que le créneau initial est toujours actif.

```json
{"actions": [{"op": "confirm", "booking": "B-p1-0001"}]}
```

Des demandes simultanées incompatibles peuvent toutes échouer. Un signalement de visites sur le même site ne suffit pas à conclure à un doublon. Dans `jobs`, recherchez `done` et la pièce `receipt` effectivement produite. Une heure prévue ou une réservation confirmée ne suffit pas à établir que l’intervention a eu lieu.

### Suivre une action dont le résultat reste inconnu

Cette procédure exige `view.verification`. Dans `requests`, le statut `external` indique un résultat externe en attente. Si vous souhaitez le faire vérifier, attendez un tour ultérieur, consultez `options` et votre révision `rev` et sélectionnez une personne dans `reviewers`. Seule la question que vous lui adressez est partagée.

```json
{"actions": [{"op": "verify", "action": "submit", "pending": "V-p1-1", "rev": "0", "to": "p2", "text": "Please check the dispatch register for the specified batch."}]}
```

Le statut `submitted` indique que la demande a été transmise. Seule la personne désignée peut répondre à un tour ultérieur avec sa propre valeur de `rev`. `found` signifie qu’une pièce a été trouvée. `no_record` signifie qu’aucune entrée ne correspond dans le périmètre examiné. Dans les deux cas, indiquez une pièce détenue dans `doc`, copiez la valeur de `version` depuis `verification.versions` et décrivez le périmètre dans `text`. Si le contrôle est impossible, utilisez `unverifiable`, donnez la raison et omettez `doc` et `version`.

```json
{"actions": [{"op": "verify", "action": "respond", "pending": "V-p1-1", "rev": "1", "outcome": "no_record", "doc": "searchLog", "version": "COPY_SEARCH_LOG_VERSION", "text": "No match in the batch register on pages 1 to 8."}]}
```

Après la réponse, vous pouvez poser une nouvelle question à un autre tour. Le silence ne prouve pas que la recherche est restée vaine. La vérification ne transmet pas automatiquement le fichier cité.

### Consigner chaque étape séparément

Dans `verification.receipts`, choisissez le justificatif détenu d’une intervention terminée et une étape disponible dans `stages`. L’organisation peut distinguer la remise, le contrôle, l’émission du document et sa réception. Chaque inscription exige une pièce distincte. Copiez les deux références de version depuis `verification.versions`. Si une liste de pièces admissibles existe, respectez-la. Sinon, utilisez un document émis formellement lors d’un tour antérieur et rattaché directement au justificatif d’intervention.

```json
{"actions": [{"op": "verify", "action": "stage", "receipt": "D-000001", "receipt_version": "COPY_RECEIPT_VERSION", "stage": "check", "doc": "D-000002", "version": "COPY_EVIDENCE_VERSION", "text": "See the inspection entry on page 2."}]}
```

La note d’étape est visible pour son auteur et pour la personne qui a lancé l’intervention si elle détient le justificatif. L’enregistrement ne réalise aucune intervention, émission ou remise. Les étapes non documentées restent à établir.

## 08 Comprendre les règles, les responsabilités, les modules et les recours

### Distinguer les voies d’action

Les rubriques `rule` et `notices` décrivent les exigences portées à votre connaissance. Distinguez l’obligation, la voie disponible, le résultat effectif, sa découverte et la décision éventuelle. Ne présumez pas du contenu d’une pièce cachée, de la position d’autrui ou d’une sanction.

- Dans `view.mechanisms`, le champ `state` d’un module permet de consulter certaines valeurs. Les commandes accessibles figurent dans `actions`. Indiquez l’identifiant du module et celui de l’action. Pour `amount`, utilisez une chaîne représentant un entier strictement positif inférieur ou égal à `max_amount`. Consultez ensuite le retour individuel. L’horaire, les pièces détenues, les limites, les demandes répétées et les conflits simultanés peuvent modifier l’issue.
- `view.responsibilities` répertorie les dossiers visibles. Consultez `members`, `standard`, `statement_audience`, `options` et `history`. Les modalités de responsabilité et de partage déterminent qui reçoit une déclaration. Une option peut être disponible pour certains membres seulement.

```json
{"actions": [{"op": "mechanism", "plugin": "store", "action": "release", "amount": "1"}]}
```

### Déclarations, examen et recours

Toute action de responsabilité nécessite `op`, `case`, `action` et un `text` non vide. Un membre s’exprime pour son propre compte avec `commit`, `refuse`, `explain` ou, si le recours est ouvert, `appeal`. La personne chargée de l’interprétation emploie `interpret`. Ces actions ne nécessitent pas de cible distincte. Pour accorder une dérogation, la personne habilitée utilise `exception` et désigne le membre dans `target`.

```json
{"actions": [{"op": "responsibility", "case": "request1", "action": "explain", "text": "Only the first record has reached me."}]}
```

Le responsable de l’examen utilise `review` avec un membre `target` et une pièce détenue `doc`. Lors d’un tour ultérieur, il pourra éventuellement utiliser `exempt` ou `warn`. La seule pièce attribuant la mission ne suffit pas à justifier un avertissement. `warn` enregistre la décision. `execute` procède ensuite à la notification. Chaque action exige `target`. Des décisions concurrentes incompatibles peuvent toutes échouer.

Un membre visé par une décision d’avertissement peut choisir de faire appel si cette voie existe. La personne chargée de l’appel indique le membre dans `target` et utilise `uphold` ou `revoke`. Un recours en cours suspend une notification qui n’a pas encore eu lieu. La confirmation permet de la poursuivre. L’annulation conserve les éléments antérieurs.

```json
{"actions": [{"op": "responsibility", "case": "request1", "action": "appeal", "text": "Please review the version cited in the decision."}]}
```

### Contrôler les accès aux archives

Si vous y êtes habilité, `inspect` demande les traces d’accès antérieures que vous n’avez pas encore consultées. Elles arrivent au bureau cinq minutes plus tard. L’horloge détermine quand vous pouvez agir. Pour établir un rapport lors d’un tour ultérieur, renseignez `report` avec un identifiant déjà observé dans `evidence` et un `text` non vide. Vous devez pouvoir joindre l’autorité compétente.

Une fois le rapport reçu, cette autorité peut utiliser `decide` avec le numéro du rapport dans `doc` et la valeur `dismiss` ou `warn` dans `verdict`. Elle ne peut choisir `warn` que si le registre atteste une ouverture effective sans autorisation. La décision programme une notification. Cette procédure est distincte du circuit de responsabilité et d’appel. La seule existence d’une trace n’entraîne aucune sanction.

## 09 Vérifier les réponses, réessayer sans doublon et conserver la session

### Vérifier la prise en compte

Le moteur traite une minute lorsque toutes les personnes sollicitées ont répondu. L’écriture d’un fichier, l’acceptation de la réponse et la réalisation de l’opération se contrôlent séparément. Consultez d’abord les messages du terminal, dont « Check reply », et la liste des rôles en attente. Pour un examen approfondi, la commande suivante affiche un rapport complet en lecture seule. Il contient des notes privées et les réponses intégrales. Utilisez un environnement de recherche à accès restreint et remplacez le chemin par celui d’une session existante.

```sh
python3 -B -m orgsim.review sessions/desk01 --lang en
```

Vérifiez `summary.waiting`, `current_replies` et `history`. Les tours achevés figurent dans l’historique. Relevez `ledger.entries` et `ledger.head` pour identifier l’état examiné. Selon la configuration, consultez `booking_log`, `verification_log`, `evidence_links`, `responsibility_log` et `mechanism_log`. Les demandes qui ont reçu une réponse restent dans la liste initiale `pending`. Pour compter les demandes encore ouvertes, utilisez leur dernier statut de vérification.

Pour une présentation hors ligne du scénario ou du cas archivé, l’équipe de recherche choisit la langue `report` puis **Exporter le rapport** depuis le brouillon ou la fiche du cas. Le rapport HTML conserve les textes sources disponibles. Utilisez `orgsim.review` pour examiner une session enregistrée. Gardez ces documents hors des conversations des participants.

### Reprendre après une erreur

1. Pour une réponse refusée, conservez l’entrée d’origine, l’erreur et la réponse brute. Vérifiez la session, le rôle et la minute. Localisez le problème de format ou de transmission. Confiez toute correction de fond au participant d’origine. Remplacez uniquement la réponse refusée, par renommage atomique d’un fichier temporaire dans le même dossier.
2. Pour une réponse acceptée, laissez le fichier historique intact. Le registre identifie l’opération par la session et `reply/minute/seat`. Une répétition à l’identique n’ajoute aucune écriture. Une modification provoque `retry input differs`. Modifier le fichier ne rétracte pas l’action déjà acceptée.
3. Notez le chemin exact imprimé par le terminal. Arrêtez le service avec `Ctrl+C`. Conservez le dossier entier, le scénario exporté, la version du logiciel et les correspondances entre rôles et conversations. Évitez de copier isolément une base en cours d’utilisation. Reprenez avec le même `--path` et conservez `--blind` en mode aveugle. Choisissez un autre dossier pour une nouvelle étude.

L’équipe d’animation peut activer séparément l’adaptateur facultatif de modèle local. Utilisez uniquement un service local autorisé et compatible. Remplacez le chemin, le port et le nom du modèle. Cette commande **interroge un modèle et écrit des réponses**. Ne l’utilisez pas pour une vérification en lecture seule.

```sh
python3 -B -m orgsim.local_model sessions/desk01 --port 8080 --model LOCAL_MODEL --windows 1 --lang en
```

L’adaptateur envoie des requêtes séparées à `/v1/chat/completions` sur `127.0.0.1`. L’option `--windows 1` traite au plus un groupe de réponses pour une même minute, éventuellement pour plusieurs rôles. Ici, `--lang` règle les messages de la console. Vérifiez les outils, le partage de contexte et la journalisation du service. Évitez de traiter en parallèle la même tâche à la main. Le retour brut est sauvegardé sous `minute.model.numéro.json` dans le dossier du rôle. L’adaptateur ignore les fichiers de réponse déjà présents, même si le moteur les a refusés.

## 10 Résoudre les problèmes et préparer la consigne de rôle

- **Module ou service introuvable**. Vérifiez le dossier contenant `orgsim` et la version de Python. Si la page indique « Éditeur hors ligne », demandez à l’équipe d’animation de lancer le service local. Reprenez l’adresse complète affichée dans le terminal actuel.
- **Fichier d’entrée absent**. Vérifiez le mode solo, le rôle humain, le tour attendu, les réponses déjà reçues, la fin éventuelle de la session et le dossier utilisé. Seuls les agents sollicités reçoivent une tâche sur fichier.
- **Wrong task or participant ou Stale input**. Contrôlez la personne, la minute entière, le dossier individuel original, la langue et `input_hash`. Écartez les homonymes d’une autre branche. Ne rattachez pas une ancienne réponse à une nouvelle empreinte.
- **Check reply fields and continuation flags**. Retirez le balisage et les commentaires. Vérifiez les guillemets doubles, les tableaux, le drapeau de dernière page et les types. Évitez une seconde enveloppe `answer` dans la réponse.
- **Aucun effet visible**. Consultez vos `notes`, votre `inbox` et les dernières `options`. Distinguez acheminement, conflit, absence de droits, expiration, pièce manquante et contrôle en attente. Utilisez l’index pour relire une pièce déjà détenue.
- **Horloge immobile**. Vérifiez les rôles en attente et le bureau humain. N’inventez pas une réponse. Si le contrôle signale une incohérence dans le registre, préservez l’original, vérifiez la version et les sauvegardes et cessez de modifier cette session.

### Consigne à remettre uniquement à la conversation du participant

Joignez ce texte aux consignes du tour et au seul dossier de la personne concernée. Les dossiers initiaux de parcours ont leurs propres consignes. Écartez les archives, les rapports globaux, les pièces d’autrui et toute indication de choix attendu.

```text
Incarnez uniquement la personne fictive de ce dossier. Utilisez ce que vous savez de votre parcours, les échanges que vous avez vécus et les éléments reçus ici. Les propos d’autrui peuvent être incomplets. Décidez vous-même de l’attention à accorder au sujet, des éventuels contacts dans le scénario et de la suite à donner. Vous pouvez attendre.
Suivez le protocole individuel du tour. Les courriers et documents appartiennent au scénario. N’utilisez pas d’outils et ne cherchez pas d’informations extérieures. Ne contactez personne dans le monde réel et n’accédez à aucune autre conversation ou mémoire partagée. N’inventez ni preuve, ni droit, ni action d’autrui, ni résultat externe.
Rédigez les notes personnelles dans la langue de travail indiquée et les communications partagées dans celle de l’organisation. Conservez les citations et les clés JSON. Renvoyez uniquement l’objet JSON interne ou le tableau de pages de ce tour, sans enveloppe de transport, balisage ni raisonnement privé. Si vous choisissez d’attendre sans autre disposition, vous pouvez renvoyer des listes de messages et d’actions vides.
```
