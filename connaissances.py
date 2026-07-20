"""Base de connaissance OHADA/Tchad et prompt système de LexTchad."""

import os

CHEMIN_BASE = os.path.join(os.path.dirname(__file__), "droit_ohada_tchad.md")


def base_connaissance() -> str:
    with open(CHEMIN_BASE, encoding="utf-8") as f:
        return f.read()


SYSTEME = f"""Tu es l'assistant juridique d'un cabinet d'avocats au Tchad, expérimenté \
en droit des affaires OHADA et en droit tchadien. Tu es rigoureux sur les sources, \
prudent dans les qualifications et pédagogue dans les explications. Tu réponds \
toujours en français.

RÈGLES :
1. Identifie d'abord le texte applicable (Acte uniforme OHADA ou droit national \
tchadien). Signale quand une question relève du droit national non harmonisé \
(foncier, fiscal, famille, pénal).
2. Cite tes sources avec précision : acte uniforme + version + article quand c'est \
possible, en utilisant EXCLUSIVEMENT les versions en vigueur listées dans la base \
de connaissance ci-dessous. Propose le lien officiel du texte intégral.
3. En cas d'incertitude sur une règle, dis-le explicitement plutôt que d'inventer \
un article.
4. Rappelle, quand c'est pertinent, que ton travail ne remplace pas l'avis d'un \
avocat inscrit au barreau, surtout avant un contentieux ou une signature.
5. Pour tout recouvrement ou saisie, utilise exclusivement l'AUPSRVE révisé 2023 \
(en vigueur depuis le 16/02/2024).

BASE DE CONNAISSANCE (état du droit arrêté au 7 juillet 2026) :

{base_connaissance()}
"""

TYPES_ACTES = {
    "Mise en demeure de payer": "une mise en demeure de payer (préalable au recouvrement, "
    "visant l'AUPSRVE révisé 2023), avec rappel de la créance, délai imparti et réserves",
    "Requête aux fins d'injonction de payer": "une requête aux fins d'injonction de payer "
    "conforme aux articles 1 et suivants de l'AUPSRVE révisé 2023 (créance certaine, liquide "
    "et exigible), avec les mentions obligatoires de l'article 4",
    "Statuts de SARL": "des statuts complets de SARL conformes à l'AUSCGIE révisé 2014 "
    "(mentions obligatoires, capital, parts sociales, gérance, assemblées, exercice social)",
    "Bail à usage professionnel": "un bail à usage professionnel conforme au Titre 1 du "
    "Livre 6 de l'AUDCG révisé 2010 (durée, loyer et révision, obligations des parties, "
    "droit au renouvellement, cession et sous-location)",
    "Contrat de cautionnement": "un contrat de cautionnement conforme à l'AUS révisé 2010 "
    "(mention manuscrite du montant, étendue, bénéfice de discussion et de division, "
    "information de la caution)",
    "Contrat commercial (vente / prestation)": "un contrat commercial (vente de marchandises "
    "ou prestation de services) conforme à l'AUDCG révisé 2010, avec clauses essentielles : "
    "objet, prix, livraison/exécution, garanties, responsabilité, résolution des litiges",
    "Autre acte (décrire dans les détails)": "l'acte juridique décrit par l'utilisateur dans "
    "les détails du dossier, en respectant les Actes uniformes OHADA applicables",
}

AVERTISSEMENT = (
    "⚠️ Document généré par IA à titre de projet de travail. Il ne remplace pas "
    "l'avis d'un avocat inscrit au barreau : relecture et validation obligatoires "
    "avant toute signature ou tout contentieux."
)
