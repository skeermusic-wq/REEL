# Pipeline Reel automatique (script, voix, montage, publication)

Ce dépôt contient le moteur de montage. Chaque exécution part d'un environnement vide : clone ce dépôt, travaille dans un dossier neuf, publie, puis nettoie.

## Comptes
- automotive.stark : science, espace, automobile. Moteur `engine/space`. Compte Windsor Instagram id `17841432536227610`.
- corpuscience : santé, corps humain, médecine. Moteur `engine/medical`. Compte Windsor Instagram id `17841436711745674`.
- levraiprix (« Le Vrai Prix ») : l'argent caché derrière les choses. Compte Windsor Instagram id `17841475693199551` (levraiprix.fr). Moteur `engine/money` (style Neo Glass) : lire `engine/money/DA.md` AVANT d'écrire s.part. Comptes de publication : voir le tableau de la section 5.
Ne jamais publier sur un compte d'un autre thème. Connecteur Windsor : `instagram`.

### Règles propres à levraiprix
- Sujet : piocher dans `idees_levraiprix.md` (ou un sujet du même esprit), jamais déjà dans topics_done.md. Alterner les formats : pourquoi c'est si cher / si peu cher, combien ça coûte à fabriquer, combien gagne vraiment..., le prix réel de..., pièges marketing, business cachés, objets qui valaient une fortune.
- Script : mêmes trois hooks, mais la première phrase est une affirmation choc ou une question (ex. « Ce qui rapporte le plus à McDo, ce n'est pas ton Big Mac. C'est le sol sous tes pieds. »). 180 à 210 mots (environ 58 s), humour léger, chiffres vérifiés par recherche web ; conversions ou estimations marquées « environ » à l'oral et « ≈ » à l'écran ; ne jamais inventer un chiffre (une courbe entre deux vrais chiffres doit le dire). CTA « Dis-moi en commentaire : ... ? » avec deux choix.
- Montage : `cat a.part h.part h2.part b.part s.part c.part d.part e.part > index.html`. Choisir dans s.part une palette unie liée au sujet (ACC, ACC2, ACC3 proches). Une scène toutes les 1 à 1,5 s, environ 36 scènes. Logo `PART('LE VRAI PRIX',{fam:'anton',size:150,sub:'<SUJET EN MAJUSCULES>'})` dans la première pause. SFX : `cat sfx_lib.py sfx_auto.py sfx_mix.py > sfx.py && python3 sfx.py` (pas de fichier de cues). Rendu environ 10 min ; mux avec `-preset veryfast -crf 20 -maxrate 9M -bufsize 18M` (sinon le fichier dépasse 100 Mo).
- Légende : la première phrase du script, ligne vide, 4 hashtags maximum.

## 1. Choisir le sujet
- Lire `topics_done.md` et ne rien répéter. Si possible, lire aussi les dernières légendes du compte via Windsor (get_fields puis get_data, connecteur instagram).
- Sujet sensationnaliste, un peu bête/ridicule mais exact, qui fait réagir (ex. « top des pires douleurs »). automotive.stark : humour, format « Et si ? / Pourquoi ? / Top ». corpuscience : pas de conseil médical personnel, pas de remède miracle, pas de protocole dangereux, pas de diagnostic.
- Vérifier chaque fait et chiffre par recherche web. Utiliser « environ », « peut-être » en cas de doute.

## 2. Script (texte de voix off)
Français, tutoiement, phrases courtes, nombres écrits en toutes lettres, 150 à 190 mots (3,2 mots/s). Structure obligatoire, trois hooks à la suite dans les 8 premières secondes :
  1. Hook 1, stopper le scroll : « Et si ... ? » (ou question choc) suivi d'une conséquence choc chiffrée.
  2. Hook 2, créer la curiosité : une phrase qui annonce que ce qui va se passer ensuite est surprenant, sans le révéler (ex. « Et ce qui arrive en premier, personne ne s'y attend. »).
  3. Hook 3, verrouiller l'attention : une promesse de récompense à la fin (ex. « Reste jusqu'à la fin, parce que le pire n'arrive qu'à la dernière seconde. »).
  Puis : explication simple, escalade (une idée par phrase courte, toujours plus spectaculaire), retournement final, CTA « Dis-moi en commentaire : ... » qui renvoie au hook 1. Pas d'emojis, pas de parenthèses. Première phrase = la question du hook = légende de la publication.
Écrire `text.txt` : le script propre, une ligne par paragraphe, sans balises.

## 3. Voix ElevenLabs
- Outil `creative_generate_speech`, voice_id `j1qkMM79X5JLC4ZM86vA` (Hugo - News Narrator), model_id `eleven_v4`, `generations_count` 1. Ne jamais relancer pour réessayer (ça facture une 2e fois).
- Dans le prompt envoyé à ElevenLabs, ajouter les balises de direction automatiquement : [excited] sur le hook, [pause] aux moments de suspense, [serious] sur les passages graves, etc. Peu de balises. Les balises ne vont JAMAIS dans text.txt.
- Récupérer le lien avec `creative_get_flow_run_status` (flow_id et session_ids retournés), puis `curl -o voice.mp3 "<url>"`. Vérifier la durée avec ffprobe ; `echo <durée> > dur.txt`.
- Vérifier que l'audio correspond au texte : environ 5,8 à 6,1 syllabes par seconde de parole.

## 4. Montage
Dossier de travail neuf `W`. Copier `engine/<style>/*` dans W, ajouter voice.mp3, text.txt, dur.txt.
1. `ffmpeg -i voice.mp3 -af silencedetect=noise=-32dB:d=0.1 -f null - 2>&1 | grep -oE "silence_(start|end): [0-9.]+" | awk '{print $2}' > sil.txt` puis ajouter DEUX lignes `0` au début de sil.txt (sinon la première phrase est perdue).
2. `python3 align.py` (affiche l'alignement clauses/segments, coût bas = bon) puis `python3 gen_d.py` (écrit d.part, les sous-titres).
3. Écrire `s.part` : une scène par idée, environ une toutes les 2 à 3 s, avec `S(t0,t1,(lt,d,T)=>svg,{z:[a,b],pill:[titre,sous-titre]})`. Lire `s.part` fourni en exemple et les helpers dans `h*.part` et `a.part` (R, C, G, TX, ST, SPACE ou bgMed, earth, bigMoon, chip, lab, ring, streaks, GLOWTX...). Une scène à corps de bloc `{...; return X}` doit fermer par `}` avant `,{pill`. Garder les textes courts (pas de débordement) et ne pas écrire sur la zone des sous-titres (y de 1550 à 1750) ni sur la pastille du haut.
4. Style dynamique : mouvement continu, entrées par rebond, compteurs, tampons, chocs ; les 6 transitions en rotation sont déjà dans e.part.
5. Assembler : space = `cat a.part h.part h2.part b.part s.part c.part d.part e.part > index.html` ; medical = `cat a.part h.part h2.part h3.part h4.part h5.part h6.part h7.part b.part s.part c.part d.part e.part > index.html`. Vérifier : extraire le `<script>` et `node --check`.
6. `python3 test.py 2 10 20 ...` (images de test t_*.jpg) + `python3 sheet.py` (planche sheet.jpg) : regarder la planche, corriger chevauchements et textes coupés.
7. `mkdir frames; python3 render.py` (30 fps, environ 2 minutes pour 60 s).
8. SFX : `cat sfx_lib.py <cues> sfx_mix.py > sfx.py && python3 sfx.py` avec un fichier de cues qui ajoute un whoosh à chaque début de scène (`add(t-0.05, whoosh(...), g, 0)`), des impacts (thud, boom, stamp) sur les tampons et révélations, pop/ping/ding sur les apparitions (voir `sfx_cues_example.py`). Volume discret.
9. Mux : `ffmpeg -y -framerate 30 -i frames/f_%04d.jpg -i voice.mp3 -i sfx.wav -filter_complex "[1:a][2:a]amix=inputs=2:normalize=0,alimiter=limit=0.95[a]" -map 0:v -map "[a]" -c:v libx264 -crf 19 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -t <durée> out.mp4`.
10. Contrôler quelques images de la vidéo finale.

## 5. Publication (Windsor : Instagram, YouTube Shorts, TikTok)
**Règle du stock (anti-spam) : au maximum UNE publication par plateforme et par exécution, jamais de rafale, y compris pendant les tests.** Les vidéos terminées sont gardées dans `stock.md`.
- Après le push de la vidéo du jour, faire `git rev-parse HEAD` et ajouter une ligne dans `stock.md` (compte, URL `https://raw.githubusercontent.com/skeermusic-wq/REEL/<sha>/videos/<slug>.mp4`, légende, statuts `non`).
- Pour CHAQUE plateforme (instagram, youtube, tiktok), publier la vidéo la plus ancienne du stock du MÊME compte dont le statut est `non` sur cette plateforme (ce peut être la vidéo du jour), avec son URL et sa légende du stock. Une seule par plateforme.
- Mettre le statut à `oui` seulement si la publication a réussi ; en cas d'échec, laisser `non` (elle sera reprise plus tard). Commit + push de `stock.md` (en cas de conflit : `git pull --rebase` puis push).
- Les publications ci-dessous décrivent comment publier sur chaque plateforme ; « URL » désigne l'URL de la vidéo choisie dans le stock.

- Copier out.mp4 dans le dépôt cloné sous `videos/<slug>.mp4`, commit, push sur `main`.
- URL publique : `https://raw.githubusercontent.com/skeermusic-wq/REEL/main/videos/<slug>.mp4` (respecter la casse REEL).
- Windsor `execute_action` : connector `instagram`, action `create_video_post`, account = id du compte, params `{"video_url": <URL>, "caption": "<première phrase du script>\n\n#tag1 #tag2 #tag3 #tag4"}`. Maximum 4 hashtags pertinents. Publier uniquement si la vidéo a été vérifiée.
- Puis publier aussi sur YouTube Shorts et TikTok (vidéo choisie selon la règle du stock), uniquement sur les comptes du même thème :

  | Compte | YouTube (Windsor, connector `youtube`, account) | TikTok |
  |---|---|---|
  | corpuscience | `143787` (chaîne Corpusience) | AUCUN : le TikTok de corpuscience est géré à la main par le créateur, ne rien y publier |
  | automotive.stark | `143783` (chaîne Achka) | skrzi.fs via METRICOOL (pas Windsor) |
  | levraiprix | `147504` (chaîne Le Vrai Prix, levraixprix@gmail.com) | AUCUN : le TikTok de levraiprix est géré à la main par le créateur, ne rien y publier |

  levraiprix Instagram : Windsor account `17841475693199551` (levraiprix.fr). Pour levraiprix : laisser `-` dans la colonne tiktok du stock.

  - YouTube : action `upload_video`, params `{"video_url": <URL>, "title": "<première phrase du script> #Shorts" (100 caractères max), "description": "<première phrase>\n\n#Shorts #tag1 #tag2 #tag3", "tags": [...], "category_id": "28", "made_for_kids": false, "privacy_status": "public"}`.
  - YouTube = UNIQUEMENT des Shorts, jamais de vidéo 16/9. Avant l'envoi, vérifier avec ffprobe que out.mp4 fait 1080x1920 (9:16, vertical) et dure moins de 180 s ; sinon ne pas publier sur YouTube et le signaler. Dans le compte rendu, donner le lien au format `https://www.youtube.com/shorts/<video_id>` (pas `watch?v=`). Le format long n'est fait que si le créateur le demande explicitement.
  - TikTok (automotive.stark uniquement) : Metricool `createScheduledPost`, blogId `8500631`, date = maintenant + 3 minutes (heure de Paris), info : `autoPublish` true, `providers` [{"network":"tiktok"}], `media` [<URL>], `text` = même légende qu'Instagram, `publicationDate` {dateTime, timezone "Europe/Paris"}, `tiktokData` {"title": <première phrase>, "privacyOption": "PUBLIC_TO_EVERYONE", "isAigc": true, "autoAddMusic": false}. Le titre TikTok est obligatoire. Metricool copie la vidéo chez lui, on peut ensuite la retirer du dépôt. Vérifier ensuite le statut avec `getScheduledPosts` ; statut stock `oui` seulement si publié. Pour corpuscience : ne rien publier sur TikTok et laisser `-` dans la colonne tiktok du stock.
  - Une seule tentative par plateforme. Si YouTube ou TikTok échoue, ne pas bloquer le reste : noter l'erreur exacte dans le compte rendu. Ne jamais publier sur un compte de l'autre thème.
- Ensuite supprimer le fichier du dépôt (commit + push). Ne pas supprimer les publications.
- Ajouter le sujet dans `topics_done.md` (commit + push).

## 6. Compte rendu
Envoyer la vidéo avec SendUserFile, puis SendUserMessage : titre, script, légende publiée, compte, id de publication Instagram, lien YouTube, résultat TikTok. En cas d'échec à une étape, ne rien publier, envoyer ce qui a été produit (script, audio, vidéo) et dire clairement ce qui a échoué. Une relecture humaine suit chaque publication.
