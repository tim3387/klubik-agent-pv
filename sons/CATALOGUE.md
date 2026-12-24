# Bibliothèque de sons de Klubik

Les fichiers sont dans `sons/lib/<catégorie>/` (mp3). **Toujours chercher ici avant de générer ou de télécharger.** Pour en ajouter : générer avec ElevenLabs (ou choisir dans une autre source), ranger le fichier, ajouter une ligne ci-dessous. Comment générer et quels prompts : `docs/guides/banque-de-sons.md`.

Catégories : `musiques/` (fonds musicaux libres de droits), `interface/` (whoosh, clics, pops, notifications, compteurs, glitch, flash), `impacts/` (impacts, montées, fins), `sport/` (ballon, sifflets, foule, gymnase), `papier/` (pages, impression, tampon), `ambiances/`.

| Fichier | Catégorie | Moment du réel | Prompt ou source | Durée |
|---|---|---|---|---|
| `musiques/like-a-loop-machine.mp3` | musiques | Fond électro rythmé, 105 battements par minute (une mesure = 2,29 s). Utilisé : réel pendule « Besoin de… ? On en parle ! » | Mixkit (id 876), Michael Ramir C., licence Mixkit Stock Music Free : usage commercial, sans mention | 2 min 09 |
| `musiques/motivating-mornings.mp3` | musiques | Fond sous une voix, positif. Utilisé : réel sponsor (−18 dB sous la voix), réel « Tes réseaux sont à l'arrêt ? » (seule, sans voix) | Mixkit (id 33), licence Mixkit Stock Music Free : usage commercial, sans mention | 1 min 36 |
| `musiques/thunder.mp3` | musiques | Fond hip-hop lourd et sombre, 95 battements par minute (un temps = 0,632 s, premier temps fort à 20,848 s). Utilisé : réel « On crée ton identité visuelle » | Mixkit (id 318), Arulo, licence Mixkit Stock Music Free : usage commercial, sans mention | 1 min 41 |

## En attendant : les sons libres de droits de Higgsfield
| Moment | Fichier (bac à sable Higgsfield, `sfx_lib/`) |
|---|---|
| Entrée d'un titre | `whoosh/swish__swosh-07.ogg` |
| Compteur qui monte | `ui_blip/kint__tick_002.ogg` |
| Pastille cochée, bouton | `ui_blip/kint__pluck_001.ogg` |
| Clic, publication | `ui_blip/kui__click3.ogg` |
| Impact (plein écran, chiffre) | `boom/kimp__impactSoft_heavy_000.ogg` |
| Glitch | `glitch/kint__glitch_001.ogg` |
| Frappe au clavier | `type/key__keypress-001.ogg` à `-004` |
| Fin sur le logo | `boom/kdig__lowDown.ogg` |

## Effets Mixkit (licence libre, usage commercial, sans mention)
| Fichier (`sons/lib/effets/`) | Usage |
|---|---|
| `verrou-mixkit-2853.mp3` (Safe lock) | « Clac » d'un cran qui se verrouille, arrivée d'un élément |
| `cran-metal-mixkit-2857.mp3` (Gear fast lock tap) | Les 45 premières ms = un petit cran de molette |

Molette (réel `2026-12-21-molette-pack-ja`) : `sfx_crans.py` dans le dossier du réel recrée le son (crans pendant la rotation, verrou + coup grave à chaque arrêt, fin sur le logo).

## Règles de mixage
Voix 0 dB, musique −18 dB, effets −10 à −6 dB, crête finale ≤ −1 dB.
