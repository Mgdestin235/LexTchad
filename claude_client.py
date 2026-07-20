"""Appels au modèle Claude pour LexTchad."""

import anthropic

import connaissances

MODELE = "claude-sonnet-5"


def _client(cle_api: str) -> anthropic.Anthropic:
    return anthropic.Anthropic(api_key=cle_api)


def consulter(cle_api: str, historique: list[dict]) -> str:
    """Répond à une question de droit. historique = [{role, content}, ...]"""
    rep = _client(cle_api).messages.create(
        model=MODELE,
        max_tokens=3000,
        system=connaissances.SYSTEME,
        messages=historique,
    )
    return rep.content[0].text


def analyser_document(cle_api: str, texte_document: str, contexte: str = "") -> str:
    """Analyse de conformité OHADA d'un document juridique."""
    consigne = (
        "Analyse le document juridique ci-dessous pour un cabinet d'avocats tchadien :\n"
        "1. **Nature et qualification** du document, texte(s) OHADA applicable(s) (version en vigueur)\n"
        "2. **Conformité** : vérifie les mentions obligatoires prévues par l'Acte uniforme pertinent\n"
        "3. **Clauses risquées, nulles ou manquantes** — pour chacune : le problème, la source "
        "(acte + article si possible), la correction proposée\n"
        "4. **Synthèse** : niveau de risque global (faible / moyen / élevé) et 3 actions prioritaires\n"
    )
    if contexte.strip():
        consigne += f"\nContexte donné par l'avocat : {contexte}\n"
    consigne += f"\n--- DOCUMENT À ANALYSER ---\n{texte_document[:60000]}"
    rep = _client(cle_api).messages.create(
        model=MODELE,
        max_tokens=4000,
        system=connaissances.SYSTEME,
        messages=[{"role": "user", "content": consigne}],
    )
    return rep.content[0].text


def rediger_acte(cle_api: str, type_acte: str, details: str) -> str:
    """Rédige un projet d'acte juridique conforme OHADA."""
    description = connaissances.TYPES_ACTES[type_acte]
    consigne = (
        f"Rédige {description}.\n\n"
        f"Détails du dossier fournis par l'avocat :\n{details}\n\n"
        "Exigences :\n"
        "- Acte complet, prêt à relire, en français juridique soigné (usages francophones)\n"
        "- Respecte toutes les mentions obligatoires prévues par l'Acte uniforme pertinent "
        "(versions en vigueur uniquement)\n"
        "- Là où une information manque, insère un champ [À COMPLÉTER : ...] plutôt que d'inventer\n"
        "- Termine par une courte note listant les articles OHADA sur lesquels l'acte s'appuie\n"
        "- Structure en titres et articles numérotés"
    )
    rep = _client(cle_api).messages.create(
        model=MODELE,
        max_tokens=4000,
        system=connaissances.SYSTEME,
        messages=[{"role": "user", "content": consigne}],
    )
    return rep.content[0].text
