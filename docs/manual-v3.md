# Sillage 3.9.1 — Prise en main et manuel de référence

Groovebox pour M-VAVE FM-1, par T-TAURI, basée sur Skiff et Felucca.
8 pistes librement assignables ; jusqu'à 256 pas par piste en quatre parties de 64 ; 448 presets de la banque précédente plus 6 presets WAVETABLE, soit 454 sons.

Version 3.9.1 approuvée par le mainteneur : elle reprend la 3.9 validée sur FM-1 et ajoute le cadre de piste sélectionnée dans LIVE JAM. Le firmware publié est le fichier exact du ZIP validé.

## Prise en main rapide

1. Sélectionne T1 à T8 avec ALGORITHM. Sur HOME, PRESETS parcourt les sons.
2. Pour essayer le nouveau moteur, charge un preset WT, ou ouvre EDIT → PRESET INIT, choisis WAVETABLE avec K1, puis appuie sur EDIT.
3. SELECT ou EDIT parcourt WAVETABLE, FILTER et WAVE SHAPE. Les knobs règlent les cartes affichées. Monte DEPTH pour entendre le mouvement de POSITION.
4. SEQ → NOTES édite la partie courante. Dans CHAIN / LIVE RECORD, K1 à K4 activent les parties A à D, à l'arrêt. Quatre parties de 64 donnent 256 pas.
5. Termine le parcours de création par SAVE SOUND puis OCT+ pour choisir un emplacement utilisateur et un nom. SAVE → PROJECT conserve le morceau.
6. Sauvegarde tes données avant installation et conserve le dossier de retour. Commence le test physique avec une piste WAVETABLE seule, puis des accords, puis un morceau complet.

## WAVETABLE — les trois pages

| Page | K1 | K2 | K3 | K4 |
| --- | --- | --- | --- | --- |
| WAVETABLE | TABLE | POSITION | RATE | DEPTH |
| FILTER | CUTOFF | RES | DRIVE | DRIFT |
| WAVE SHAPE | SUB | FOLD | ENV | libre |

### Tables et mouvement

TABLE propose DIGITAL, VOCAL, GLASS, SPECTRAL et STRINGS. Ce sont cinq banques originales de quatre formes interpolées, avec une version limitée en harmoniques pour les aigus. Elles ne contiennent pas de tables commerciales copiées. STRINGS donne une couleur de cordes, sans reproduire une machine à cordes complète.

POSITION balaie les formes d'une banque. RATE fixe la vitesse du mouvement et DEPTH son amplitude. Pour écouter le caractère d'une table sans mouvement automatique, mets DEPTH à zéro et tourne POSITION sur une note ou un accord tenu.

RATE reste en Hertz sur sa plage habituelle. En tournant K3 sous son minimum, tu entres dans les divisions SYNC : 4BAR, 2BAR, 1/1, 1/2, 1/4, 1/8, 8T, 1/16, 16T, 1/32. Remonte pour revenir aux Hertz. Une division correspond à un cycle complet de modulation. Les valeurs T sont des triolets ; 1/1 représente quatre temps de noire. La vitesse suit le tempo utilisé par le moteur, y compris le tempo mesuré d'une horloge MIDI externe lorsqu'il est disponible. La modulation synchronisée est commune aux voix d'une piste et se réinitialise au démarrage du transport ; la vitesse libre reste propre aux voix.

### Filtre, caractère et accordage

CUTOFF fixe la fréquence du passe-bas, RES sa résonance et DRIVE sa saturation. DRIFT désaccorde lentement chaque voix, indépendamment de RATE. Sa courbe est progressive : environ ±6 cents à mi-course et ±24 cents au maximum. Commence vers 20–40 % pour rester discret ou 60–80 % pour l'entendre davantage. À zéro, le son correspond exactement à la version sans DRIFT dans les tests des six presets. DRIFT n'ajoute pas d'oscillateur ni de voix d'unison.

SUB ajoute une sinusoïde une octave sous la note. FOLD replie légèrement la forme pour enrichir les harmoniques ; son intensité s'atténue dans les aigus. ENV règle l'influence de l'enveloppe sur POSITION, en positif ou négatif. Les réglages du son, y compris RATE/SYNC, SUB, FOLD et DRIFT, sont conservés par une sauvegarde de son ou de projet.

Presets ajoutés : WT MORPH PAD, WT DIGI BASS, WT SILK LEAD, WT BELL PICK, WT VOX PAD et WT INIT. La banque précédente reste intacte ; les six ajouts ne rééquilibrent pas les familles à 64 sons chacune.

## Parties A-B-C-D et longueur de séquence

Une piste peut enchaîner une, deux, trois ou quatre parties. Chaque partie contient jusqu'à 64 pas : les totaux de 128, 192 et 256 supposent que toutes les parties font 64 pas. Avec une longueur plus courte, le total est la somme des parties actives.

À l'arrêt, SEQ → CHAIN / LIVE RECORD : K1 à K4 règlent la longueur de A à D de 1 à 64 pas. B–D peuvent être OFF sous 1 ; A reste active. La partie précédente doit faire 64 pas pour activer la suivante. Seule la dernière partie active peut être plus courte : A64+B32 donne 96 pas. Raccourcir une partie désactive les suivantes sans effacer leurs notes. Les longueurs suivent dans le séquenceur et se sauvegardent avec le projet.

SELECT et les appuis brefs sur SEQ parcourent les parties à l'arrêt, puis les autres pages. PRESETS déplace la sélection dans la partie et passe à la suivante lorsqu'il arrive au bout. Les parties ont des couleurs distinctes. Les outils BAR et CLEAR ALL PARTS indiquent la portée de l'action : partie/mesure, ou toutes les parties de la piste sélectionnée. L'effacement des huit pistes est une autre commande.

Pendant PLAY, SELECT circule dans les deux sens sans arrêt de lecture. NOTES suit la partie jouée ; ouvrir cette page ne charge pas manuellement une autre partie. L'activation des parties reste réservée à l'arrêt. Enregistrement et automation suivent les parties actives ; les réglages de son et de groove concernent la piste. Les automations peuvent avoir un contenu différent dans chaque partie.

La banque existante de 64 motifs est partagée entre les projets. Huit pistes avec quatre parties utilisent 32 motifs avant les copies de protection et autres données. 256 pas ne signifie pas une banque illimitée. Si la mémoire de motifs est pleine, ne supprime pas tes sauvegardes pour forcer une action.

## Polymétrie et commandes live

SEQ → PATTERN : K1 LENGTH choisit 1 à 64 pas par partie. En tournant sous 1 STEP, il propose les mesures compatibles : 3/4, 5/4, 7/4, 3/8, 5/8, 7/8, 9/8 et 11/8. K2 DIV ne propose que les combinaisons donnant un nombre entier de pas, dans la limite de 64 par partie. En sens inverse, changer DIV adapte la longueur à la mesure sélectionnée.

Exemples : 5/4 en 1/16 = 20 pas par partie ; 7/8 en 1/16 = 14 pas. Cinq pas en 1/16 donnent 5/16, pas 5/4. Toutes les parties actives d'une piste partagent sa mesure et sa division. Les autres pistes gardent leurs propres longueurs. Le tempo est commun ; le métronome et les grilles globales ne deviennent pas huit horloges indépendantes.

Pendant PLAY, LENGTH et DIV affichent un astérisque pour le choix en attente, appliqué en fin de mesure courante, ou en fin de boucle si elle est plus courte. Le contenu des notes n'est pas étiré ni réécrit. STOP mémorise les longueurs des parties ; SAVE PROJECT conserve le morceau. Les notes masquées par une réduction de longueur restent disponibles en rallongeant. Certaines opérations qui modifient structurellement la longueur reviennent au mode de longueur en pas.

GLO maintenu ouvre LIVE JAM. ALGORITHM sélectionne T1 à T8 : un cadre coloré entoure son couple SOLO/MUTE. Le nom de la piste et du son apparaît en gros en bas. K1–K3 pilotent trois paramètres du moteur chargé ; K4 garde le volume. Pour WAVETABLE : POSITION, CUTOFF, RES, VOLUME. Un nouvel appui sur GLO ferme la couche, même s'il est prolongé. OCT− restaure les trois commandes sonores Live Jam des huit pistes, sauf les volumes. Mutes, solos et RESET ALL restent immédiats ; PRESETS n'ajoute pas de quantification ici.

Les conditions de pas 1:2 / 1:4 restent comptées par passage de partie, pas par cycle A-B-C-D entier. FILL continue de concerner tous les événements du pas auquel sa condition est affectée.

## Référence des autres fonctions

### Commandes de façade

| Commande | Utilisation |
| --- | --- |
| HOME | Affiche les huit pistes. Rappuie sur HOME pour passer à la vue spectre. |
| ALGORITHM | Sélectionne la piste. Les pages de piste et les potards suivent cette sélection. |
| SELECT | Parcourt les pages de la section ouverte. En PERFORM, règle le moment de lancement. |
| PRESETS | Parcourt les sons sur HOME. Sa fonction dépend de la page, par exemple le pas dans NOTES ou TRACK / SCENE dans PERFORM. |
| KNOB 1 à 4 | Modifient les quatre paramètres ou actions affichés à l’écran. |
| OCT− / OCT+ | Changent l’octave en jeu. Sur les pages d’action, OCT+ valide l’action affichée et OCT− permet de revenir. |
| PLAY / REC | Démarrent ou arrêtent la lecture et pilotent l’enregistrement. |

### HOME et choix des sons

HOME montre le son et la séquence de chaque piste. La piste sélectionnée affiche sa famille de son. Les pistes de batterie indiquent DRUM ou DRUM‑X. WAVETABLE s’ajoute aux moteurs ci-dessous. La vue spectre trace les fréquences et laisse brièvement une marque aux crêtes. À gauche du triangle, **V** indique les voix occupées et le budget disponible. À droite, **CPU** représente le temps consacré au calcul audio et son pic sur le matériel. L’aperçu Web affiche **CPU --**. PRESETS parcourt toutes les familles sur HOME ; le numéro P001…P454 ou U… apparaît dans l’en-tête. K4 garde son paramètre propre au moteur.

Les familles couvrent les basses, leads, nappes, claviers, plucks, batteries et effets. Parmi les moteurs du sélecteur, **ANALOG** sert à la synthèse analogique virtuelle, **TRIO** aux timbres à plusieurs oscillateurs, **FM6** à la synthèse FM, **PHASE** au travail de la phase, **VOICE** aux formants et **GRAIN** aux textures granulaires. **SAMPLE** joue des sons échantillonnés, **SLICE** joue leurs découpes, et **DRUM / DRUM‑X** servent aux kits. Les pages EDIT s’adaptent au moteur chargé.

### EDIT, ENV, LFO et SEL

- **EDIT 1 / EDIT 2** donnent accès aux réglages propres au moteur. Selon le son, tu peux aussi trouver des pages d’opérateurs FM, de lanes de batterie ou de découpes de samples.
- **VOICE** règle le mode de jeu, le glide et la priorité. **VOICE 2** propose ALLOC (rotation ou réutilisation des voix), DETUNE (désaccord en unison) et SPREAD (largeur stéréo).
- **PRESET INIT** se trouve à la fin d’EDIT. Choisis le moteur sur K1, puis appuie sur EDIT pour ouvrir les pages du son initialisé. Le parcours de création se termine désormais par SAVE SOUND : OCT+ ouvre le choix de l’emplacement utilisateur et du nom. Voir le chapitre Sound Design ci-dessous.
- **ENV 1** règle l’évolution du niveau de la note. Attack fixe le temps de montée, Decay la descente vers le niveau Sustain, et Release l’extinction après la fin de la note.
- **ENV 2** fournit une seconde courbe indépendante. Pour ouvrir le filtre rapidement sur une nappe à attaque lente, va dans **LFO → MOD**, choisis un routage avec K1, **ENV 2** comme source, **CUTOFF** comme destination, puis règle la quantité.
- **LFO / LFO 2** règlent la vitesse, la forme, la phase, le fondu et les options de synchronisation ou de déclenchement. **MOD** relie une source de modulation à un paramètre.
- **SEL** ouvre SCALE, CHORD et FOLLOW. SCALE définit la gamme et sa transposition, CHORD configure les accords et le strum, et FOLLOW règle le suivi entre pistes. La quantification de hauteur dans SCALE concerne les notes jouées. La quantisation de REC concerne leur placement dans le temps.

### SEQ, REC et SONG — outils conservés

| Page | Utilisation |
| --- | --- |
| **NOTES** | Piste mélodique (hauteur, position, durée, vélocité) ou grille de batterie (lane, frappe, accent, vélocité). PRESETS déplace la sélection dans la grille mélodique. |
| **BAR** | Édite une mesure de la piste sélectionnée. Voir les commandes ci-dessous. |
| **FEEL** | Règle le comportement des pas, dont la probabilité et les répétitions ou flams selon la grille et le type de piste. |
| **EVOLVE** | Ajoute des notes mélodiques temporaires dans la gamme. K1 quantité, K3 octave -1/0/+1, K4 durée. OCT− reset piste, OCT+ reset toutes les pistes. |
| **PATTERN** | K1 longueur par partie / mesure, K2 division compatible, K3 swing, K4 gate. PRESETS règle le sens de lecture. Voir les chapitres A-B-C-D et polymétrie. |
| **GROOVE** | K1 Humanize, K2 Accent, K3 Timing, K4 Velocity. Les réglages sont propres à la piste. |
| **GROOVE 2** | K1 ajoute des variations de decay sur les pistes de batterie. |
| **AUTOMATION** | Consulte et édite les changements de paramètres enregistrés. Pour un verrou de paramètre, tiens un pas et tourne un potard compatible. |
| **SONG** | Compose une liste d’entrées par piste. K1 sélectionne l’entrée, K2 choisit son contenu, K3 règle les répétitions et K4 règle le mode SONG. OCT+ valide la sélection affichée. ALGORITHM accède aux huit pistes. |

Double-clique sur **REC** pour ouvrir les options d’enregistrement. La première page rassemble le métronome, le précompte et le niveau du clic. Avec SELECT, passe à **QUANTIZE**. **K4** sélectionne T1 à T8, **K1** choisit la grille et **K2** active ou désactive la quantisation. **TRACK** reprend la division de la piste. **D** signifie pointé et **T** triolet. La grille va de la blanche au trente-deuxième, avec des variantes pointées et triolets jusqu’au seizième.

**Éditer une mesure dans un pattern.** Arrête la lecture et ouvre **SEQ → BAR** sur la piste voulue. **K1** sélectionne la mesure, **K2** choisit l’action et **K3** règle la destination de **PASTE**. L’écran indique la piste et les pas concernés.

| Action | Effet |
| --- | --- |
| **COPY** | Copie la mesure sélectionnée. Appuie sur **OCT+** pour la mémoriser. |
| **PASTE** | Remplace le contenu de la mesure de destination. La division, le nombre de pas, le type de piste (mélodique ou batterie) et le mode kit/lane doivent être compatibles. |
| **DUPLICATE** | Insère une copie juste après la mesure sélectionnée. Il faut une mesure complète et assez de place dans la limite de 64 pas. |
| **CLEAR** | Vide la mesure en conservant sa place et la longueur du pattern. |
| **DELETE** | Retire la mesure et raccourcit le pattern. Pour vider une mesure unique, utilise **CLEAR**. |

Appuie sur **OCT+** pour appliquer l’action. Pour **PASTE**, **CLEAR** et **DELETE**, appuie une seconde fois sur **OCT+** pour confirmer, ou sur **OCT−** pour annuler. Les verrous et l’automation suivent l’édition d’une piste ou d’un kit entier. Sur **DRUM** et **DrumX**, **K4** choisit **KIT** ou une lane. Sur une lane, l’édition porte sur les frappes et les accents. Passe en **KIT** pour **DUPLICATE** ou **DELETE**.

Si le pattern est utilisé par plusieurs entrées de **SONG**, utilise d’abord **COPY+** dans **SONG** pour créer une copie indépendante.

**Effacer une piste.** Sélectionne la piste avec ALGORITHM, maintiens SEQ et utilise **CLEAR** dans SEQ TOOLS.

**Effacer le pattern sur les huit pistes.** Arrête la lecture, place-toi sur l’emplacement voulu, puis maintiens **SEQ + G5** environ une seconde. L’écran indique la lettre concernée. Relâche avant la fin de l’appui pour annuler.

### FX et mixeur GLO

| Ordre FX | Portée et réglages |
| --- | --- |
| INSERT FX | Effet de piste ; Juno Chorus I/II et dosage selon le type. |
| DRIVE | Distorsion de piste, type et tonalité. |
| SLICER | Découpage rythmique de la piste. |
| DUCK | Piste de déclenchement, profondeur et relâchement. |
| EQ GAIN puis EQ FREQ | Quatre gains puis quatre fréquences, de grave à aigu, par piste. |
| FX MIX | Dosages distorsion, chorus, delay et réverb de la piste. |
| REVERB SEND TONE | Tonalité et coupe-bas de l'envoi réverb de cette piste ; ce n'est pas un autre insert. |
| DELAY GLOBAL | Envoi de la piste sur K1 ; les autres réglages agissent sur le bus partagé. |
| REVERB GLOBAL | Envoi de la piste sur K1 ; type, taille et decay concernent le bus partagé. |

Dans **GLO → MIXER**, les quatre potards règlent **LEVEL, PAN, REV SEND et DLY SEND** de la piste sélectionnée. Dans les pages **BUS GLOBAL**, les réglages concernent l’effet partagé. La réverb propose **Room, Spring, Hall et Stadium**. Le pré‑delay se trouve sur la deuxième page de réverb globale. Le delay global a son propre dosage MIX. Le chorus global est également réglable depuis GLO.

En dernière page de GLO, **FINAL MASTER** traite le mix stéréo. K1 (LOUD) augmente le gain, K2 (CEILING) fixe le plafond des crêtes internes, K3 (WIDTH) élargit la stéréo et K4 (MASTER FX) active ou désactive le traitement. La jauge montre la réduction de gain. HOME affiche MASTER ON ou MASTER OFF. Le traitement est désactivé par défaut.

### MIDI

Maintiens HOME puis relâche pour ouvrir le menu. Choisis MIDI avec ALGORITHM et fais défiler les lignes avec PRESETS. Les huit entrées **T1 CHANNEL** à **T8 CHANNEL** permettent de régler les canaux. Par défaut, chaque piste utilise le canal du même numéro. AUTO CHANNEL peut réserver un canal pour jouer la piste sélectionnée.

### Mixeur live et PERFORM

**Un appui long sur GLO verrouille le mixeur live ouvert.** Un appui bref le ferme. Les huit paires vont de gauche à droite. Tiens une **blanche** pour isoler sa piste. Appuie brièvement sur la **noire à sa droite** pour couper ou réactiver cette même piste. En tenant la noire, tu la coupes temporairement. **E5 = ALL** réactive les pistes mutées et annule les solos. **F5 = FILL** active le fill pendant l’appui. **G5 = TAP** sert à taper le tempo. ALGORITHM choisit la piste T1 à T8. Les trois premiers knobs suivent les commandes principales de son moteur et K4 règle uniquement son volume. Pour WAVETABLE, ils deviennent POSITION, CUTOFF, RES, VOLUME. Les réglages restent en place en quittant la couche ; SAVE SOUND ou SAVE PROJECT permet de les conserver. Le bas de l’écran indique la piste, le son et le moteur, puis ALGORITHM: CHOOSE TRACK. OCT− restaure les trois commandes sonores Live Jam des huit pistes, sans modifier les volumes.

**ARP maintenu** ouvre et verrouille PERFORM. **ARP + HOME** est un deuxième raccourci. Appuie brièvement sur HOME ou ARP pour fermer la vue. Un appui bref sur ARP depuis la vue normale ouvre les réglages d’arpégiateur de la piste. Les deux pages règlent notamment le mode, la division, les octaves, le gate, le swing, la probabilité et le maintien.

- **KEYS TRACK.** Tourne ALGORITHM pour sélectionner la piste. Les touches blanches correspondent aux emplacements **A à P**. La lettre mise en évidence indique le pattern actif. Le nom affiché est celui du son chargé.
- **KEYS SCENE.** Tourne PRESETS pour choisir SCENE. Maintiens SAVE et appuie sur une touche blanche pour mémoriser la combinaison d’entrées et de mutes. Appuie ensuite sur cette blanche pour la rappeler.
- **LAUNCH.** SELECT choisit **LOOP** (fin de boucle de la piste), **BAR** (prochaine mesure), **BEAT** (prochain temps) ou **NOW** (immédiat).
- **Potards.** K1 agit sur le timbre selon le moteur, K2 sur la réverb, K3 sur le delay, K4 sur le volume. Les valeurs restent en place quand tu relâches les commandes. **OCT+** rétablit sur la piste sélectionnée les valeurs qu’elle avait avant tes ajustements dans PERFORM.
- **Touches noires.** Elles commandent les mutes des huit pistes. Un appui bref programme la bascule au point LAUNCH. L’indication **BLACK: MUTE** rappelle leur rôle.

### Batterie, DrumX et samples

**DRUM** donne accès aux lanes du kit et à leurs paramètres. **DRUM‑X** permet de sculpter séparément les sons du kit. Dans **EDIT → SOUND**, sélectionne la lane en jouant sa touche et parcours ses pages. Dans **EDIT → LANE MIX**, sélectionne la lane à mixer. **K4 → FX** active ou coupe les effets de cet instrument. Quand FX est coupé, le pictogramme est barré.

Pour importer un kick, ouvre l’éditeur Sillage dans Chrome ou Edge, relie le FM‑1 en USB et autorise MIDI/SysEx. Dans **Samples**, sélectionne **USR1**, importe le fichier et lance son transfert. Le parcours jusqu’à USR1 a été testé en simulation. Le transfert USB et la lecture du sample après redémarrage restent à valider sur appareil.

### SAVE et nommage

- **SAVE → USER.** Arrête la lecture, choisis un emplacement avec **K1**, tourne **K4** pour sélectionner **SAVE**, puis valide avec **OCT+**. Donne un nom et valide avec **OCT+**. Un emplacement déjà occupé demande une confirmation. K2 donne accès au chargement et K3 à l’effacement ou au renommage selon l’action choisie.
- **SAVE → PROJECT.** Arrête la lecture, choisis l’emplacement avec **K1**, sélectionne **SAVE** avec **K4** puis valide avec **OCT+**. Dans l’écran de nommage, **OCT+** confirme et **OCT−** annule. Pour rouvrir un morceau, utilise l’action **LOAD** avec **K3**, puis valide.
- **SAVE → PATTERNS** donne accès à la réserve de patterns utilisée par SONG. Le mode PERFORM sert à rappeler leurs emplacements ou des scènes pendant le jeu.

## Glossaire

| Terme | Signification |
| --- | --- |
| **Piste** | Un son ou un kit, sa séquence et ses réglages. |
| **Preset** | Un son mémorisé avec ses paramètres. |
| **Pattern** | Une séquence de notes ou de frappes. A à P repèrent les emplacements de la piste. |
| **Scène** | Une combinaison d’entrées et de mutes rappelable en live. |
| **Voix / Unison** | Une voix est une unité de synthèse active. L’unison superpose plusieurs voix pour une note. |
| **Send / Bus / Insert** | Le send dose l’envoi d’une piste, le bus traite les envois partagés et l’insert agit directement sur une piste. |
| **Quantize / Humanize** | Quantize recale les notes sur la grille. Humanize introduit des variations de jeu. |
| **Flam / Ratchet / Probabilité** | Frappes rapprochées, répétitions dans un pas et chance qu’un événement se déclenche. |
| **Parameter lock** | Valeur d’un paramètre imposée sur un pas précis. |
| **Mute / Solo / Duck** | Couper une piste, l’isoler, ou baisser son niveau au déclenchement d’une autre piste. |
| **USR** | Emplacement de samples utilisateur. |


## Création et performance — utilisation détaillée

### Sound Design : créer, éditer puis sauver un son

Pour modifier un preset déjà chargé, appuie sur EDIT normalement : le choix du moteur n'est pas imposé. Pour partir d'un son initialisé, parcours EDIT jusqu'à PRESET INIT. K1 choisit le moteur ; appuie ensuite sur EDIT pour valider et démarrer le parcours de création.

Les pages de ce parcours ont un fond bleu plus marqué. SELECT et les appuis successifs sur EDIT font défiler les pages propres au moteur. Les quatre knobs commandent les paramètres affichés. Une étoile indique que le son a été modifié. Le changement d'une note de séquence ou du mixage n'est pas à lui seul une modification du preset.

SAVE SOUND se trouve **à la fin du parcours de création**, après les pages du moteur. Appuie sur OCT+ pour ouvrir SAVE → USER. À l'arrêt, K1 choisit l'emplacement ; utilise l'action SAVE et OCT+ pour accéder au nom et confirmer. Confirme explicitement le remplacement d'un emplacement occupé. SAVE SOUND enregistre le son, pas le morceau : SAVE → PROJECT reste nécessaire pour conserver le projet.

Quitter EDIT avec une autre touche restaure la couleur normale. Revenir dans EDIT peut reprendre le parcours ; changer de piste ou de moteur peut le réinitialiser.

### EVOLVE : enrichir une phrase sans détruire l'original

Ouvre SEQ et tourne SELECT jusqu'à EVOLVE, après FEEL. ALGORITHM choisit une piste parmi les huit. Les moteurs de batterie et ceux dont le clavier déclenche des sons mappés ne sont pas traités. Une phrase vide ne génère pas de mélodie.

| Commande | Action |
| --- | --- |
| K1 | Quantité de notes ajoutées, 0–100. Les ajouts occupent des pas libres et suivent la gamme sélectionnée. |
| K2 | Non utilisé dans cette version. |
| K3 | Octave des prochains ajouts : -1, 0 ou +1. |
| K4 | Durée des ajouts, de 5 à 100 % d'un pas ; valeur initiale 50 %. |
| OCT− | RESET TRACK : retirer les ajouts de la piste sélectionnée. |
| OCT+ | RESET ALL : retirer les ajouts des huit pistes. |

Exemple : monte K1 à octave 0 pour ajouter quelques notes. Passe K3 à +1 et monte encore K1 : les premiers ajouts restent en octave 0 et les suivants sont plus hauts. Descendre K1 retire les derniers ajouts ; les recréer utilise l'octave désormais sélectionnée. K4 règle les notes ajoutées, jamais la durée des notes originales.

Pendant la lecture, WAIT indique une modification en attente du prochain début de boucle de la piste. La génération est stable pour une même phrase et ses réglages : elle ne recrée pas un hasard complet à chaque tour.

**EVOLVE est une surcouche temporaire de lecture.** Les notes originales et la banque de patterns ne sont pas réécrites. Sauver le projet ne fige pas les ajouts. Charger/créer un projet ou redémarrer réinitialise cette surcouche. RESET ne réinitialise pas le mixage ni les effets. La V3 corrige le voile noir/clignotement qui précédait le redessin de cette page.

### Transposition en direct

Maintiens ENV environ une demi-seconde pour ouvrir TRANSPOSE et libérer tes mains. Un appui bref sur ENV ou HOME ferme la page. K1 ou ALGORITHM sélectionne une piste ; K2 décide si elle appartient au groupe transposé. K3 choisit NOW, 1/8, 1/4, 1/2 ou BAR. Les moteurs DRUM et DRUM-X sont automatiquement exclus.

Le clavier demande un décalage en demi-tons **par rapport à F4**, qui représente zéro. Ce n'est pas le choix d'une tonique absolue. La touche demandée clignote jusqu'à l'application quantifiée, puis reste allumée. Appuie sur F4 pour retrouver la hauteur d'origine. Quitter la page ne remet pas automatiquement à zéro ; STOP annule une demande encore en attente. La transposition n'est pas sauvegardée dans le projet.

### FX HOLD quantifiés et retour sur le temps

Maintiens FX pour verrouiller la page live ouverte. Un appui bref sur FX permet d'en sortir. Les effets se déclenchent avec les touches étiquetées à l'écran.

| Knob | Fonction |
| --- | --- |
| K1 FILTER | Filtre passe-bas/passe-haut sur le signal direct ; les retours de réverb/delay restent indépendants. |
| K2 QUANTIZE | NOW, 1/8, 1/4, 1/2, 1 BAR, 2 BAR ; remplace le réglage CRUSH de cette page live. |
| K3 THROW | Réglage Throw. |
| K4 DEPTH | Profondeur de l'effet ; le libellé peut s'adapter à l'effet. |

La grille régit le démarrage et l'arrêt des effets live concernés. Pour un retour au début de la mesure, choisis 1 BAR et demande l'arrêt avant la frontière souhaitée. Le retour ne conserve pas une pente d'effet qui masquerait le premier kick. Les effets de piste et les queues des bus globaux restent indépendants : arrêter un effet live ne coupe pas toute la réverb du morceau. Les commandes de mute et FILL ne deviennent pas des effets quantifiés.

### FILL : préparation et accès direct

Dans SEQ → FEEL, choisis un pas avec PRESETS puis tourne K1 CHANCE au-delà de 100 % : FILL ne joue que pendant le Fill et !FILL joue hors Fill. Les conditions 1:2, 2:2 et 1:4 à 4:4 sont également conservées.

Dans FX HOLD, maintiens la dernière touche E, **E5 marquée FILL**, pour activer le Fill, puis relâche-la. Elle remplace l'ancien effet VINYL, reste momentannée même dans une page verrouillée et n'attend pas la grille des effets. L'accès existant via F5 dans le mixeur live GLO reste disponible.

**Une condition est portée par un pas entier.** Si kick, charley et caisse claire partagent ce pas, ils partagent sa condition. Aucun Fill par instrument indépendant ni piste Fill supplémentaire n'est ajouté. Il n'y a pas de restriction de l'accès FILL aux seules pistes de batterie.

## Contrôleurs MIDI et import FM6

Le menu MIDI conserve les canaux T1 à T8, AUTO CHANNEL, MIDI IN, NOTES OUT, CC OUT, THRU, REMOTE et MIDI LEARN. Respecte le routage MIDI IN choisi pour viser la piste voulue.

| CC standard | Paramètre |
| --- | --- |
| 5 / 7 / 10 | Glide / volume / panoramique |
| 71 / 74 | Résonance / filtre ou brillance, selon les capacités du moteur |
| 72 / 73 / 75 | Release / attack / decay |
| 91 / 93 / 94 | Réverb / chorus / delay |
| 1 / 64 | Molette de modulation / sustain |

Pour MIDI LEARN : MENU → MIDI → MIDI LEARN, OCT+ ; tourne le knob du paramètre sur le FM-1, puis le contrôle MIDI externe. Répète et termine avec OCT+. Dix affectations personnalisées sont disponibles. Un CC appris vise un paramètre d'une piste précise et supplante son affectation standard. OCT− efface l'affectation du paramètre choisi ; LEARN CLEAR efface l'ensemble. Les réglages d'apprentissage sont conservés dans les paramètres. Cela ne signifie pas que tous les paramètres ont simultanément un CC standard. Le pitch bend reçu pour jouer n'est pas enregistré comme automation de molette dans cette version.

Dans l'éditeur web, FM6 → Import SysEx ouvre un fichier DX7 .syx mono-son ou une banque de 32 sons. Sélectionne un son, envoie-le à une piste puis sauvegarde-le en preset utilisateur pour le conserver. La banque importée est parcourue dans l'éditeur ; il n'existe pas de banque DX7 complète réservée dans le firmware. Le transfert et la conservation après redémarrage doivent être confirmés sur le matériel utilisé.

## Samples, éditeur et compatibilité 3.9.1

Le piano d'usine reste présent et alimente encore 13 presets SAMPLE et 19 presets GRAIN. Son remplacement par FM6 a seulement été discuté. Les samples flûte et sax avaient été retirés dans la branche 3.256 ; les 41 presets correspondants ont été recréés avec ANALOG/TRIO. Les anciens projets personnalisés dépendant de ces sources ne retrouveront pas leur timbre original.

USR1 à USR3 restent dans leurs partitions dédiées de 80 Kio par emplacement, en-têtes compris. La petite marge RAM du programme n'est pas leur espace de stockage. Le ZIP n'augmente pas la taille de ces partitions.

Ouvre Web/editor.html dans Chrome ou Edge, connecte le FM-1 et autorise MIDI/SysEx. L'éditeur lit les moteurs et leurs paramètres sur l'appareil ; la version locale reconnaît le RATE Hz/SYNC du WAVETABLE et regroupe ses commandes. Les bibliothèques et la comparaison A/B restent disponibles. La comparaison A/B ne sauvegarde pas automatiquement en flash.

L'éditeur de séquence travaille sur la partie de 64 pas actuellement chargée, pas sur une grille unique de 256 pas. Crée et navigue les parties A-B-C-D sur le FM-1 ; ne suppose pas qu'un export de patch simple contient l'ensemble du morceau. Sauvegarde le projet et les données de l'appareil pour conserver le morceau complet. Les transferts USB et la persistance des samples doivent être testés sur le matériel utilisé.

La version 3.9.1 est publiée après approbation du mainteneur. Les tests de simulation ne remplacent pas une mesure de charge sur votre FM-1.

Cette livraison porte le nom Sillage 3.9.1 et l'identité USB FM-1_946391. Le chemin de réverbération est plus économique (Hall/Stadium et predelay nul), à équations et sortie entière inchangées. Le piano reste présent. Ni Bluetooth MIDI, ni automation de pitch bend, ni Fill par instrument ne sont ajoutés. La polyphonie reste partagée entre les pistes, jusqu'à 16 voix lorsque les deux cœurs sont disponibles.

Le dossier Retour Sillage 3.9 contient le fichier exact de la 3.9 validée et son installateur. Conservez des sauvegardes séparées. Voir le rapport de compilation joint pour les marges exactes ; le navigateur ne mesure pas le CPU du FM-1.


## Version finale 3.8 : RESET ALL dans LIVE JAM

GLO maintenu ouvre LIVE JAM. ALGORITHM choisit la piste, K1-K3 sculptent le son et K4 regle son volume. OCT- restaure les trois commandes sonores Live Jam des huit pistes a leurs valeurs d’entree. Volumes, notes, mutes et solos sont conserves. Un preset/moteur remplace est protege d’une restauration incompatible. Mutes, solos et RESET ALL restent immediats : pas de quantisation Live Jam ajoutee.

## Enregistrer la molette MIDI CC1 (MODW)

Sélectionner la piste et affecter MODW à une destination, par exemple CUTOFF, dans LFO → MOD avec une profondeur audible. Lancer PLAY puis REC sur cette piste. Bouger la molette CC1 du clavier MIDI pendant la boucle. Désarmer REC, puis rejouer sans toucher la molette : les événements MODW se rejouent par pas. SAVE PROJECT conserve cette automation. Le pitch bend n’est pas enregistré par cette fonction.
