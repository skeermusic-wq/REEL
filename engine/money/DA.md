# Moteur `money` v2 : style « Neo Glass » (compte « l'argent caché derrière les choses »)

Futuriste et propre : noir profond, lueurs aurore qui dérivent, cartes en verre dépoli à liseré lumineux avec reflet qui balaie,
objets brillants irisés, orbites chrome, ondes, particules, typo mot par mot (flou vers net) avec mots-clés en dégradé d'accent.
Transitions lumineuses très visibles : flares anamorphiques, fuites de lumière, brûlure et scintillement pellicule.
Pas de HUD caméra, pas de dithering ni de scanlines. Post : glow + grain très fin.

## Accents par vidéo
Dans s.part, choisir trois couleurs liées au sujet : `ACC='#..';ACC2='#..';ACC3='#..';`
(encre : cyan / magenta / jaune ; argent : bleu / violet / menthe ; or : or / orange / blanc ; luxe : champagne / rose / blanc...).

## Rythme
- Une scène toutes les 1 à 1,5 s (1,7 s max ; un SPLIT ou une QUOTE peut aller jusqu'à 2 s). Environ 35-40 scènes pour 60 s.
- Ne jamais enchaîner deux fois le même modèle. Placer le logo PART('LE VRAI PRIX',{fam:'anton',size:150,sub:'ÉPISODE XX · SUJET'}) dans la première pause (10-13 s).
- Les 10 transitions tournent seules (flare, brûlure pellicule, zoom flou, flash d'accent, whip pan, anneau de lumière, fuite magenta, scintillement pellicule, rayons, glitch). Forcer : `{tr:n}`.
- Contenu entre y 260 et 1480 ; y 1540-1740 réservé aux sous-titres (mot par mot).

## Modèles (h2.part)
| Modèle | Usage |
|---|---|
| `TITLE(texte,{hl,deco,size,top})` | Phrase-clé mot par mot. `deco` : 'orbit', 'ripple', 'rays'. `\n` pour couper. |
| `HERO(objet,{title,sub,hl,orbit,ripple,level,label})` | Objet brillant : drop, cart (cartouche, `level` 0-1, `label`), printer, gem, coin, bottle, perfume. |
| `NUM('2 000 €',{label,sub,icon})` | Grand nombre qui compte dans une carte en verre inclinée. |
| `RANK([{label,val,txt,icon,hl}],{title})` | Classement en barres de verre (comparaisons de prix). |
| `CHART([valeurs],{label,value,tag,col})` | Courbe dans une carte en verre (`col:RED` pour une chute). |
| `ICONS(texte,[pictos],{hl})` | Icônes vitrées en parallaxe autour d'un mot. |
| `QUOTE(texte,auteur,{ini,size})` | Citation tapée mot par mot dans une carte en verre. |
| `STEPS([étapes],{title})` | Étapes qui se cochent ; préfixe `!` = étape en échec (rouge). |
| `RING(pct,{pre,label,hl})` | Anneau de progression avec pourcentage. |
| `SLAM(MOT,{sub})` | Mot géant condensé en dégradé qui s'écrase. Révélations (2-3 par vidéo max). |
| `ORBIT(mot,{sub})` | Mot / nombre au centre d'anneaux chrome. |
| `RIPPLE(texte,{icon})` | Ondes concentriques autour d'une icône. |
| `PART(texte,{fam,size,sub})` | Particules qui forment un texte (logo). |
| `SPLIT({icon,label,value,sub},{...},{ca,cb})` | Deux cartes face à face (comparaison, question finale). |
| `FLOOD(texte)` | Fond plein dégradé + texte blanc (relance « Mais attends... »). |

Pictogrammes : printer, drop, cart, chip, euro, percent, up, down, lock, eye, warn, check, cross, bottle, perfume, brush, trash, quote, coin, blade.
Options de S() : `{z:[a,b]}` zoom caméra, `{tr:n}` transition, `{cut:1}` coupe sèche. `HL=[...]` : mots surlignés dans les sous-titres.

## SFX
`cat sfx_lib.py sfx_auto.py sfx_mix.py > sfx.py && python3 sfx.py` : un son par transition et par modèle, calé automatiquement sur s.part.

## Rendu et encodage
`cat a.part h.part h2.part b.part s.part c.part d.part e.part > index.html` puis `python3 test.py ...` + `python3 sheet.py` pour contrôler,
puis `mkdir frames; python3 render.py` (environ 10 min pour 60 s). Mux avec débit plafonné (limite GitHub 100 Mo) :
`ffmpeg -y -framerate 30 -i frames/f_%04d.jpg -i voice.mp3 -i sfx.wav -filter_complex "[1:a][2:a]amix=inputs=2:normalize=0,alimiter=limit=0.95[a]" -map 0:v -map "[a]" -c:v libx264 -preset veryfast -crf 20 -maxrate 9M -bufsize 18M -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -t <durée> out.mp4`
