"""Parcours comparés : le même cas, sous le droit actuel et sous la réforme.

Les données sont écrites ici, en Python, et déposées dans la page sous forme
de JSON : le comparateur les lit sans qu'aucun chiffre n'existe en double.

**Trois colonnes, et non deux.** La version précédente mettait en regard des
délais CONSTATÉS aujourd'hui et des délais PROMIS par la réforme : deux barres
qui n'ont pas la même nature, comparées sur la même échelle. Un journaliste
avait raison d'appeler cela trompeur. La colonne du milieu rétablit la
comparaison honnête — ce que la loi garantit aujourd'hui, c'est-à-dire presque
rien —, et les barres promises sont hachurées pour qu'on ne les confonde pas
avec des mesures.

Deux autres corrections, moins visibles et tout aussi nécessaires :

* **l'étape consulaire est rétablie** dans la colonne proposée. Le visa long
  séjour relève du code des visas européen ; le programme ne le supprime pas
  et ne peut pas le supprimer. La faire disparaître de notre colonne, c'était
  s'attribuer un gain que la réforme ne produit pas ;
* **la durée de présence exigée apparaît** comme une étape, y compris quand
  elle vaut zéro mois pour le cas considéré. L'engagement 1 la conserve comme
  critère ; le comparateur l'avait effacée.

Et une troisième, de décembre 2026 : **on n'additionne que les étapes qui se
suivent**. Six mois d'interdiction de travailler et l'instruction de la demande
d'asile courent ensemble ; un recours n'existe qu'en cas de refus. Chaque
durée dit aussi d'où elle vient, ou qu'elle est notre estimation.
"""

from __future__ import annotations

import json

from .. import gabarit as g

PAGE = {
    "fichier": "parcours.html",
    "titre": "Parcours comparés — aujourd'hui et sous la réforme",
    "description": (
        "Ingénieure, aide-soignante, saisonnier, étudiant diplômé, demandeur "
        "d'asile : combien de temps avant de travailler légalement en France "
        "en pratique, ce que la loi garantit aujourd'hui, et ce qu'elle "
        "garantirait sous le programme libéral."),
}

# D'où vient une durée qu'aucune publication ne donne. L'écrire à côté de la
# barre est la règle de ce site : un chiffre sans source s'annonce comme tel.
ESTIMATION = "notre estimation, sans source publiée"
PROMESSE = "ce que fixerait la loi que nous proposons"


def _etape(libelle: str, mois: float | None, source: str,
           compte: bool = True) -> dict:
    """Une étape du parcours, en mois.

    ``mois`` vaut ``None`` quand aucun terme n'est garanti : le total devient
    indéfini. ``compte`` vaut ``False`` pour une étape qui ne retarde pas le
    premier jour de travail légal — elle court en même temps qu'une autre,
    vient après l'embauche, ou n'arrive qu'en cas de refus. Elle est montrée,
    et n'entre pas dans le total : additionner deux délais qui courent
    ensemble gonflait l'écart que ce comparateur affiche.
    """
    return {"libelle": libelle, "mois": mois, "source": source,
            "compte": compte}


CAS = [
    {
        "cle": "ingenieur",
        "nom": "Ingénieure recrutée par une PME",
        "resume": "Diplômée d'un master, hors Union européenne, encore à "
                  "l'étranger, embauchée en CDI par une entreprise de "
                  "40 salariés.",
        "colonnes": [
            {"genre": "constate", "titre": "Aujourd'hui, en pratique",
             "etapes": [
                 _etape("Recherche d'un employeur", 3, ESTIMATION),
                 _etape("Dossier d'autorisation de travail, déposé par "
                        "l'employeur", 0.5, ESTIMATION),
                 _etape("Instruction, situation de l'emploi comprise", 2,
                        "deux mois, au terme desquels le silence vaut refus "
                        "(Service Public)"),
                 _etape("Visa long séjour au consulat", 2, ESTIMATION),
                 _etape("Validation du visa en ligne", 3,
                        "dans les trois mois de l'arrivée ; le travail est "
                        "permis dès le premier jour (Service Public)", False),
             ]},
            {"genre": "garanti", "titre": "Aujourd'hui, ce que la loi garantit",
             "etapes": [
                 _etape("Autorisation de travail et visa : aucune réponse "
                        "garantie, le silence vaut refus", None,
                        "Service Public"),
                 _etape("Carte de séjour, ensuite : 90 jours, puis refus "
                        "implicite", 3, "CESEDA, art. R. 432-2, depuis "
                        "octobre 2026", False),
             ]},
            {"genre": "promesse",
             "titre": "Avec le programme, ce que la loi garantirait",
             "etapes": [
                 _etape("Recherche d'un employeur", 3,
                        "inchangée ; " + ESTIMATION),
                 _etape("Dépôt en ligne : contrat, identité, casier", 0.5,
                        ESTIMATION),
                 _etape("Décision ou silence valant accord", 2,
                        "huit semaines, " + PROMESSE),
                 _etape("Visa long séjour au consulat", 2,
                        "étape maintenue, code des visas européen ; "
                        + ESTIMATION),
             ]},
        ],
        "note": "Pour elle, le programme ne raccourcit pas le délai : il "
                "change la réponse. Au bout de deux mois, le silence vaut "
                "refus aujourd'hui, il vaudrait accord demain, et la "
                "situation de l'emploi ne pourrait plus lui être opposée. Si "
                "son salaire est assez élevé, le titre « talent » la dispense "
                "déjà d'autorisation de travail.",
    },
    {
        "cle": "aide-soignante",
        "nom": "Aide-soignante dans un Ehpad",
        "resume": "Déjà en France depuis trois ans, employée sans titre dans "
                  "un établissement qui ne trouve personne, dans une région "
                  "où son métier est en tension.",
        "colonnes": [
            {"genre": "constate", "titre": "Aujourd'hui, en pratique",
             "etapes": [
                 _etape("Trois ans de présence exigés (art. L. 435-4)", 0,
                        "déjà atteints ici"),
                 _etape("Preuves du travail et dépôt du dossier, sans "
                        "l'accord de l'employeur", 1.5, ESTIMATION
                        + " ; la salariée dépose elle-même (circulaire du "
                        "5 février 2024)"),
                 _etape("Instruction en préfecture, décision "
                        "discrétionnaire", 6,
                        "six mois au mieux dans l'Essonne, fin 2026 ; cela "
                        "varie beaucoup d'une préfecture à l'autre"),
                 _etape("Recours devant le tribunal", 8,
                        "seulement en cas de refus ; " + ESTIMATION, False),
             ]},
            {"genre": "garanti", "titre": "Aujourd'hui, ce que la loi garantit",
             "etapes": [
                 _etape("Aucun droit : l'admission exceptionnelle est "
                        "discrétionnaire, et l'article L. 435-4 expire le "
                        "31 décembre 2026", None, "CESEDA"),
             ]},
            {"genre": "promesse",
             "titre": "Avec le programme, ce que la loi garantirait",
             "etapes": [
                 _etape("Douze mois de présence et six mois d'activité "
                        "exigés", 0, "déjà atteints ici"),
                 _etape("Preuves du travail et dépôt en ligne", 1.5,
                        ESTIMATION),
                 _etape("Décision ou silence valant accord", 2,
                        "huit semaines, " + PROMESSE),
             ]},
        ],
        "note": "C'est le cas que la loi de 2024 a voulu traiter par une voie "
                "« métiers en tension » temporaire, discrétionnaire, et qui "
                "expire dans quelques semaines. Cette voie dispense déjà de "
                "l'accord de l'employeur et admet déjà la preuve par faisceau "
                "d'indices : le programme la rend permanente, l'ouvre à tous "
                "les métiers et en fait un droit.",
    },
    {
        "cle": "saisonnier",
        "nom": "Saisonnier agricole",
        "resume": "Quatre mois de récolte, un employeur identifié, un retour "
                  "prévu au pays.",
        "colonnes": [
            {"genre": "constate", "titre": "Aujourd'hui, en pratique",
             "etapes": [
                 _etape("Dossier d'autorisation de travail, déposé par "
                        "l'employeur", 0.5, ESTIMATION),
                 _etape("Instruction de la demande", 2,
                        "deux mois, au terme desquels le silence vaut refus "
                        "(Service Public)"),
                 _etape("Visa au consulat", 2, ESTIMATION),
                 _etape("Saison suivante : nouvelle autorisation de travail",
                        2.5, "la carte vaut trois ans, mais chaque contrat "
                        "demande une autorisation (Service Public)", False),
             ]},
            {"genre": "garanti", "titre": "Aujourd'hui, ce que la loi garantit",
             "etapes": [
                 _etape("Aucune réponse garantie avant la récolte : le "
                        "silence vaut refus", None, "Service Public"),
             ]},
            {"genre": "promesse",
             "titre": "Avec le programme, ce que la loi garantirait",
             "etapes": [
                 _etape("Dépôt en ligne par l'employeur", 0.5, ESTIMATION),
                 _etape("Décision ou silence valant accord", 2,
                        "huit semaines, " + PROMESSE),
                 _etape("Visa au consulat", 2,
                        "étape maintenue ; " + ESTIMATION),
                 _etape("Saison suivante : aucune démarche", 0,
                        "titre de quatre ans, qui vaut autorisation de "
                        "travailler", False),
             ]},
        ],
        "note": "La première saison, le programme ne fait pas gagner de "
                "temps : il garantit une réponse. Le gain vient ensuite, "
                "quand le titre suffit et que l'employeur n'a plus "
                "d'autorisation à demander à chaque contrat. Les titres "
                "saisonniers ont reculé d'environ 30 % en un an.",
    },
    {
        "cle": "etudiant",
        "nom": "Étudiant diplômé d'un master français",
        "resume": "Formé en France, il cherche un premier emploi dans son "
                  "domaine, payé au moins 2 846 € bruts par mois.",
        "colonnes": [
            {"genre": "constate", "titre": "Aujourd'hui, en pratique",
             "etapes": [
                 _etape("Recherche d'emploi, sous la carte « recherche "
                        "d'emploi »", 6, ESTIMATION + " ; la carte dure un an "
                        "et permet de travailler sans autorisation (Service "
                        "Public)"),
                 _etape("Passage au statut de salarié", 3,
                        "90 jours au plus, puis refus implicite ; il "
                        "travaille déjà", False),
             ]},
            {"genre": "garanti", "titre": "Aujourd'hui, ce que la loi garantit",
             "etapes": [
                 _etape("Carte « recherche d'emploi », puis carte de "
                        "salarié : 90 jours chacune, et le silence vaut refus",
                        None, "CESEDA, art. R. 432-2, depuis octobre 2026"),
             ]},
            {"genre": "promesse",
             "titre": "Avec le programme, ce que la loi garantirait",
             "etapes": [
                 _etape("Recherche d'emploi, sous le titre étudiant", 6,
                        "le titre vaut autorisation de travailler ; "
                        + ESTIMATION),
                 _etape("Déclaration de changement de situation", 0.5,
                        ESTIMATION + " ; il travaille déjà", False),
             ]},
        ],
        "note": "Dans ce cas favorable, le droit actuel fait déjà presque "
                "tout : pas d'écart de délai. Le programme compte pour les "
                "autres diplômés, ceux dont l'emploi est moins payé ou hors "
                "de leur domaine : ils doivent aujourd'hui obtenir une "
                "autorisation de travail avant de commencer.",
    },
    {
        "cle": "asile",
        "nom": "Demandeur d'asile",
        "resume": "Il veut travailler en attendant la décision, et a trouvé "
                  "un employeur. Plus d'une demande sur deux aboutit "
                  "aujourd'hui à une protection.",
        "colonnes": [
            {"genre": "constate", "titre": "Aujourd'hui, en pratique",
             "etapes": [
                 _etape("Enregistrement et dépôt à l'OFPRA", 1, ESTIMATION),
                 _etape("Interdiction de travailler", 6,
                        "six mois à compter du dépôt (CESEDA, "
                        "art. L. 554-1)"),
                 _etape("Autorisation de travail demandée par l'employeur", 2,
                        "deux mois au plus ; ici, le silence vaut accord "
                        "(Service Public)"),
                 _etape("Instruction par l'OFPRA", 5.4,
                        "163 jours en 2025 ; court en même temps que "
                        "l'interdiction", False),
                 _etape("Recours devant la CNDA", 5.5,
                        "5 mois et 15 jours en 2025, en cas de rejet", False),
             ]},
            {"genre": "garanti", "titre": "Aujourd'hui, ce que la loi garantit",
             "etapes": [
                 _etape("Accès au travail fermé pendant six mois", 6,
                        "CESEDA, art. L. 554-1"),
                 _etape("Autorisation de travail, silence valant accord", 2,
                        "Service Public"),
             ]},
            {"genre": "promesse",
             "titre": "Avec le programme, ce que la loi garantirait",
             "etapes": [
                 _etape("Enregistrement, droit de travailler ouvert aussitôt",
                        0.5, PROMESSE),
                 _etape("Instruction et recours", 6,
                        "six mois opposables, trois à terme ; il travaille "
                        "déjà", False),
             ]},
        ],
        "note": "Le parcours d'aujourd'hui suppose que l'OFPRA n'a pas encore "
                "statué au bout de six mois. Or il statue en 5,4 mois en "
                "moyenne : beaucoup de demandeurs n'obtiennent donc jamais ce "
                "droit pendant la procédure. Une protection accordée, elle, "
                "ouvre aussitôt le travail.",
    },
]


def duree(colonne: dict) -> float | None:
    """Le total d'une colonne : les étapes comptées, ou ``None`` si l'une
    d'elles n'a pas de terme. Le script du site fait la même somme."""
    mois = [e["mois"] for e in colonne["etapes"] if e["compte"]]
    return None if None in mois else sum(mois)


# L'échelle des barres, en mois. Elle doit dépasser le parcours le plus long,
# faute de quoi la barre est écrêtée sous un total qui la dément : un test le
# vérifie.
DUREE_MAX = 12


def construire() -> str:
    corps = g.affiche(
        "La proposition",
        "Le même cas, <span class=\"serif\">trois colonnes</span>",
        "Une politique migratoire ne se juge pas sur un principe mais sur ce "
        "qu'elle fait subir à quelqu'un. Choisissez une situation : la page "
        "montre ce qui se passe aujourd'hui, ce que la loi garantit "
        "aujourd'hui — le plus souvent, aucune réponse — et ce qu'elle garantirait "
        "sous le programme.")

    options = "".join(
        f'<option value="{c["cle"]}">{c["nom"]}</option>' for c in CAS)

    corps += f"""
<div class="creme" id="comparateur">
  <p class="surtitre">Comparateur</p>
  <h2>Combien de temps avant de travailler légalement&nbsp;?</h2>
  <form class="filtres" id="choix">
    <div>
      <label for="cas">Situation</label>
      <select id="cas" name="cas">{options}</select>
    </div>
  </form>
  <p class="discret" id="resume-cas"></p>
  <ul class="legende-barres">
    <li><span class="temoin constate" aria-hidden="true"></span>Plein&nbsp;:
    délai <strong>constaté ou estimé</strong></li>
    <li><span class="temoin garanti" aria-hidden="true"></span>Hachuré&nbsp;:
    délai <strong>promis par un texte</strong></li>
    <li>«&nbsp;Hors total&nbsp;»&nbsp;: ne retarde pas le premier jour de
    travail</li>
  </ul>
  <div id="resultat" aria-live="polite"></div>
  <noscript>
    <p>Le comparateur a besoin de JavaScript. Les mêmes parcours sont décrits
    en toutes lettres dans <a href="aujourdhui.html">Aujourd'hui</a> et dans
    <a href="programme.html">Le programme</a>.</p>
  </noscript>
</div>
"""

    corps += g.note(
        "<p><strong>Ce que ces barres comparent, et ce qu'elles ne comparent "
        "pas.</strong> La première colonne additionne des délais publiés, quand "
        "ils existent, et nos estimations, signalées comme telles ; elle "
        "varie fortement selon la préfecture, la nationalité et "
        "le dossier. Les deux autres sont des <em>promesses de texte</em>, "
        "hachurées pour cette raison : celle du milieu est la promesse du "
        "droit actuel, celle de droite serait celle de la loi que nous "
        "proposons. Comparer une mesure à une promesse sans le dire serait "
        "trompeur, et ce comparateur le faisait.</p>", "avertissement")

    corps += """
<h2 id="lecture">Ce que ces parcours ont en commun</h2>
<p>Le programme ne fait gagner du temps que dans deux cas sur cinq : le demandeur
d'asile et l'aide-soignante sans titre. Il y assouplit les conditions, et nous
l'assumons. Pour l'ingénieure, le saisonnier et l'étudiant, le délai jusqu'au
premier jour de travail reste le même : ce qui change, c'est la réponse. Partout,
l'identité est vérifiée et le casier consulté, et l'étape consulaire subsiste
pour qui arrive de l'étranger.</p>
"""

    corps += g.points([
        ("L'acte qu'on supprime",
         "L'autorisation de travail, doublon d'un titre de séjour qui dit déjà "
         "qui est là et à quel titre."),
        ("Le délai qu'on borne",
         "Huit semaines et un silence valant accord : le demandeur connaît "
         "d'avance la date à laquelle il aura une réponse, et l'inaction de "
         "l'administration ne lui coûte plus son titre."),
        ("Le pouvoir discrétionnaire qu'on remplace",
         "Des critères écrits et chiffrés, opposables devant un juge, au lieu "
         "d'une appréciation au cas par cas qu'aucun demandeur ne peut "
         "anticiper."),
    ])

    corps += """
<div class="actions">
  <a class="bouton" href="programme.html">Lire les sept engagements</a>
  <a href="objections.html">Les objections</a>
</div>
"""

    donnees = json.dumps({"cas": CAS, "dureeMax": DUREE_MAX},
                         ensure_ascii=False, indent=1)
    corps += (f'<script type="application/json" id="donnees-parcours">'
              f"{donnees}</script>")
    return corps


SCRIPTS = '<script src="moteur/js/parcours.js" defer></script>'
