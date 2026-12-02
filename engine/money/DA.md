# Moteur `money` : DA « Le Vrai Prix » (l'argent caché derrière les choses)

Univers rétro-futur **par les animations**, pas par des filtres : pas de HUD caméra, pas de dithering, pas de scanlines.
Le post-traitement ajoute seulement un glow léger et un grain très fin ; pixelisation / aberration RGB uniquement pendant les transitions et micro-glitchs.

## Règles de rythme
- Une scène toutes les 1 à 1,5 s (jamais plus de 1,7 s). Environ 40 scènes pour 60 s.
- Ne jamais enchaîner deux fois le même modèle. Alterner fonds sombres, fond bleu plein (FLOOD, YEAR flood) et fond crème (CARDS, avec `light:1`).
- Les 10 transitions tournent automatiquement (flash, whip pan, glitch RGB, pixelisation, flash bleu, balayage arc-en-ciel, zoom traversant, flare, brûlure orange, roulement). Forcer avec `{tr:n}` si besoin.
- Contenu entre y 260 et 1480 ; y 1520-1720 réservé aux sous-titres.

## Palette
Noir #050607, vert billet #3DFF8F, bleu électrique #2B59FF, orange #FF5A1F (courbe de bourse, fil rouge), crème #F1E9D6, rouge #FF2D3A, jaune or #FFD23F, arc-en-ciel (logo et transition).

## Modèles (h2.part)
| Modèle | Usage |
|---|---|
| `AD(obj,titre,sous-titre,o)` | Objet chrome (`'diamond'`, texte, ou fonction) flottant sur grille néon + titre condensé. Ouverture / chute. |
| `KW(petit,GROS,o)` | Mot-clé géant condensé italique avec écho en contour + courbe orange. `col` BLU/PH/RED. |
| `STAMP(MOT,o)` | Mot géant glitch RGB qui tremble. Révélations, retournements. |
| `FLAP([mots],o)` | Tableau à palettes façon panneau d'aéroport. `acc:[i]` = ligne en orange. Mots de 12 lettres max. |
| `LED(forme,o)` | Objet lumineux sur panneau à points. Formes : diamond, ring, coin, bill, bar, globe, vault, arrow, text (`g:'€'`). `col`, `gl` (G,B,O,R). |
| `PRICE(val,unité,o)` | Prix géant au compteur à rouleaux. `col:RED` pour les baisses. |
| `YEAR(année,o)` | Année au compteur, sur grille ou `flood:BLU`. |
| `RATIO(n,total,sprite,o)` | Grille de sprites pixel (ring, gem, coin, heart, lock, box, bride), n allumés. |
| `CHART([valeurs],o)` | Courbe boursière qui se dessine, `tag`, `labels`, `col:RED` pour une chute. |
| `RECEIPT([[gauche,droite],...],o)` | Ticket de caisse qui s'imprime, `head`, `total`. |
| `CARDS([{txt,y,at}],o)` | Fond crème, cartes néo-brutalistes + courbe orange. Mettre `{light:1}` dans les options de S(). |
| `VS([label,valeur,détail],[...])` | Duel de deux valeurs. |
| `FLOOD(petit,gros)` | Fond bleu plein + mot blanc. |
| `LOGO(['LE VRAI','PRIX'],{sub})` | Nom du compte avec traînée arc-en-ciel (une fois par vidéo, vers 10-13 s). |

Options de S(t0,t1,fn,{z:[a,b], r:[a,b], light:1, tr:n, cut:1, post:{...}}) : z = zoom de caméra, light = scène claire.
`HL=[...]` dans s.part : débuts de mots à surligner en vert dans les sous-titres (les nombres sont surlignés seuls).

## SFX
Automatiques : `cat sfx_lib.py sfx_auto.py sfx_mix.py > sfx.py && python3 sfx.py` lit s.part et place un son par transition et par modèle (palettes, compteurs, imprimante, tampons...).

## Rendu et encodage
`mkdir frames; python3 render.py` (rendu + post-traitement, environ 10 min pour 60 s sur 2 cœurs).
Mux avec débit plafonné (sinon le grain fait dépasser 100 Mo, limite GitHub) :
`ffmpeg -y -framerate 30 -i frames/f_%04d.jpg -i voice.mp3 -i sfx.wav -filter_complex "[1:a][2:a]amix=inputs=2:normalize=0,alimiter=limit=0.95[a]" -map 0:v -map "[a]" -c:v libx264 -preset veryfast -crf 20 -maxrate 9M -bufsize 18M -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -t <durée> out.mp4`
Assemblage : `cat a.part h.part h2.part b.part s.part c.part d.part e.part > index.html`.
