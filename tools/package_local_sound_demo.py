from pathlib import Path
import base64,re
root=Path(__file__).resolve().parents[1]
out=root.parents[1]/"outputs/Sillage V3 test local"
out.mkdir(parents=True,exist_ok=True)
html=(root/"docs/demo.html").read_text(encoding="utf-8")
wasm=(root/"build/sillage-sound-local.wasm").read_bytes()
html,n=re.subn(r'Promise\.resolve\(Uint8Array\.from\(atob\("[^"]+"',lambda m:'Promise.resolve(Uint8Array.from(atob("'+base64.b64encode(wasm).decode()+'"',html)
assert n==1
html=html.replace('const STORE = "sillage-emu-flash"','const STORE = "sillage-v3-sound-test-local-flash"')
html=html.replace('<title>Sillage · FM-1</title>','<title>Sillage V3 · local</title>')
html=html.replace('<small class="version">Sillage · 8 pistes</small>','<small class="version">SILLAGE V3 · TEST LOCAL</small>')
# This is an offline test page; no firmware installer and no connection to a physical FM-1.
target=out/"Sillage - SOUND DESIGN local.html"
target.write_text(html,encoding="utf-8")
(out/"Sillage V3 local.html").write_text(html,encoding="utf-8")
(out/"LIRE MOI.txt").write_text('SILLAGE — TEST LOCAL V3\n\nOuvrir Sillage - test SAVE SOUND.html dans Chrome ou Edge, puis cliquer sur le bouton de demarrage. Aucun firmware n’est installe sur votre FM-1.\n\nUne etoile devant le nom du son indique une modification par rapport au preset charge. Le volume, le panoramique, les mutes, le groove et les notes ne declenchent pas cette etoile.\n\nEDIT : tourner SELECT jusqu’a la derniere page SAVE SOUND. K1 choisit l’emplacement utilisateur. OCT+ ouvre le nom (apres confirmation si emplacement occupe). K1 deplace le curseur, K2 choisit le caractere. OCT+ sauvegarde, OCT- annule.\n\nSAVE > USER reste disponible. La sauvegarde demande une lecture arretee. Les sauvegardes de cette simulation sont separees de celles de la version publique.\n\nCes essais ne constituent pas une validation physique du FM-1. Les 128 pas ne sont pas implementes ici. Rien n’est publie sur GitHub ou sur le Hub.\n',encoding="utf-8")
print(target)
readme=out/"LIRE MOI.txt"
text=readme.read_text(encoding="utf-8").replace("Ouvrir Sillage - test SAVE SOUND.html", "Ouvrir Sillage - test SAVE SOUND v2.html")
text=text.replace("K1 choisit l’emplacement utilisateur. OCT+ ouvre le nom", "OCT+ ouvre la page USER. K1 choisit l’emplacement utilisateur. OCT+ ouvre le nom")
readme.write_text(text,encoding="utf-8")
readme.write_text("SILLAGE — SOUND DESIGN — TEST LOCAL\n\nOuvrir Sillage - SOUND DESIGN local.html dans Chrome ou Edge, puis demarrer la simulation.\n\nEDIT > PRESET INIT : K1 choisit le moteur, puis EDIT confirme. Le fond devient bleu petrole et le contexte SOUND DESIGN indique le moteur. Parcourir les pages moteur avec SELECT ou EDIT : la derniere est SAVE SOUND, sans repasser par PRESET INIT. ENV, LFO et FX restent accessibles par leurs boutons et conservent la teinte du parcours.\n\nSur SAVE SOUND, OCT+ ouvre USER. K1 choisit un emplacement, OCT+ ouvre le nom, puis OCT+ sauvegarde. La lecture doit etre arretee pour sauvegarder. Un emplacement occupe demande confirmation. Le fond habituel revient apres sauvegarde ou sortie par HOME.\n\nUne etoile indique un son modifie par rapport au preset charge. SAVE > USER reste disponible. Simulation locale uniquement : aucun firmware installe, aucune modification sur GitHub ou le Hub. Les 128 pas ne sont pas inclus.\n",encoding="utf-8")
with readme.open('a',encoding='utf-8') as f:
 f.write('\nCOMPENSATION DE FIN FX : la transition anti-clic commence avant la limite quantifiee afin que le signal direct soit revenu sur cette limite. Une demande dans les dernieres millisecondes attend la limite suivante si la transition ne peut plus tenir sans clic. Les queues naturelles des bus delay/reverbe restent celles du morceau.\n')
 f.write('\nSOUND DESIGN : symbole onde + faders sur PRESET INIT, fond bleu profond sature, textes secondaires plus contrastes. FX : retour des filtres LPF/HPF directement au signal sec a l’arret quantifie, avec une transition anti-clic de 128 echantillons (environ 3 ms), sans la remontee progressive du cutoff. Les reverbes et delays globaux ne sont pas modifies.\n')
 f.write('\nFX HOLD / FX LATCH : le knob 2 QUANTIZE remplace CRUSH. NOW, 1/8, 1/4, 1/2, 1 BAR ou 2 BAR ; defaut 1/4. Les debuts et fins des effets au clavier suivent la grille. Les mutes restent directs. En mode momentane, relacher avant le declenchement annule la demande ; en mode verrouille, un nouvel appui demande l’arret sur la grille. Reglage conserve pendant la session, pas apres extinction.\n')
 f.write('\nTRANSPOSE INTEGRE AU VRAI CODE LOCAL V3\nMaintenir ENV 0,5 seconde pour ouvrir TRANSPOSE et le garder ouvert. ENV court ou HOME ferme la vue. ENV court hors TRANSPOSE conserve les enveloppes. K1 ou ALGORITHM : piste ; K2 : inclure/exclure ; K3 : NOW, 1/8, 1/4, 1/2, BAR. Clavier : F4 = zero ; autres touches = demi-tons relatifs. La touche demandee clignote jusqu’a la limite choisie, puis reste allumee. Les moteurs DRUM et DRUM-X sont exclus du traitement. Les notes et presets ne sont pas reecrits. Le reglage est temporaire, non enregistre dans le projet. Sortir de la vue conserve la transposition ; STOP annule une demande encore en attente. Les enveloppes, FX, sons et SOUND DESIGN/SAVE SOUND restent ceux de Sillage. Le generateur de styles abandonne n’est pas integre. Validation physique et compilation cible de cette integration restent a faire.\n')
text=readme.read_text(encoding='utf-8').replace('bleu petrole','bleu profond sature')
text=text.replace('ENV, LFO et FX restent accessibles par leurs boutons et conservent la teinte du parcours.', 'Le bleu est reserve a EDIT. Tout autre bouton restaure immediatement la couleur normale, y compris FX HOLD, sans perdre le son en cours.')
readme.write_text(text,encoding='utf-8')
with readme.open('a', encoding='utf-8') as f:
 f.write('\nV3 EVOLVE : SEQ > FEEL > EVOLVE. ALGORITHM selectionne T1 a T8. K1 dose les notes ajoutees de 0 a 100 %. OCT- remet la piste selectionnee a zero ; OCT+ remet toutes les pistes a zero. Pendant la lecture, le dosage et les resets prennent effet au debut de la prochaine boucle de chaque piste (WAIT). Les notes ajoutees sont stables, suivent ROOT/SCALE et passent par le suivi harmonique existant ; la phrase originale, ses accords et ses liaisons ne sont pas reecrits. DRUM, DRUM-X et les moteurs avec clavier de zones sont exclus. Une phrase vide reste vide. Les petits carres montrent les notes originales et les ajouts prevus dans le bloc de 16 pas affiche.\n')
 f.write('K3 OCTAVE : -1, 0, +1. Ce choix s\'applique seulement aux prochains ajouts lorsque K1 augmente : les ajouts precedents conservent leur octave. Descendre K1 retire les derniers ajouts ; les remonter utilise l\'octave alors selectionnee. Les ajouts occupent les pas vides, sans superposition de couches sur un meme pas. K4 LENGTH : duree des notes ajoutees, de 5 a 100 % d\'un pas, par defaut 50 %. Les notes originales conservent leur duree. En lecture, le nouveau dosage et la nouvelle duree attendent la prochaine boucle.\n')
 f.write('EVOLVE est temporaire : ni les ajouts, leur octave, leur duree ni le dosage ne sont sauvegardes dans les projets. Charger/creer un projet ou redemarrer remet EVOLVE a zero. Les notes supplementaires utilisent la polyphonie existante ; la charge et le resultat restent a valider sur le FM-1 physique. Aucun changement GitHub.\n')
 f.write('\nPOINT FX TOUJOURS OUVERT : le retour quantifie des FX est encore signale en retard a l\'ecoute. La compensation de 3 ms ne constitue pas une correction validee ; ce chantier est conserve pour plus tard.\n')

# Current local V3 status supersedes the earlier experimental FX note.
text = readme.read_text(encoding='utf-8')
a = text.find('\nCOMPENSATION DE FIN FX :')
b = text.find('\nSOUND DESIGN :', a)
if a >= 0 and b >= 0:
 text = text[:a] + '\nRETOUR FX V3 : la sortie anticipe la transition lorsque possible et impose le retour au signal d’origine sur la limite choisie. Une demande tardive ne reporte plus l’arret a la mesure suivante. La grille suit l’horloge du sequenceur, y compris apres changement de tempo.\n' + text[b:]
a = text.find('\nPOINT FX TOUJOURS OUVERT :')
if a >= 0: text = text[:a]
text += '\nFILL DANS FX HOLD : le dernier E (E5) remplace VINYL. Maintenir la touche active le Fill existant sur toutes les pistes conditionnees ; relacher le desactive, meme avec FX LATCH ou une grille 2 BAR. Le Fill de GLO reste disponible. Les effets habituels des pistes et les retours delay/reverbe ne sont pas desactives par la sortie des effets live.\n'
text += 'Tests locaux : fin quantifiee normale et tardive, premier temps apres changement de tempo, FILL/NOT FILL, acces GLO, mutes, EVOLVE, sauvegarde et transposition. L’ecoute sur FM-1 physique doit encore confirmer le resultat et les transitions. Aucun envoi GitHub.\n'
readme.write_text(text, encoding='utf-8')
