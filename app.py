"""LexTchad — Assistant juridique IA pour cabinets d'avocats au Tchad.

Droit des affaires OHADA + droit tchadien. Claude propose, l'avocat valide.
"""

import os

import streamlit as st

import claude_client as cc
import connaissances
import documents
import storage

st.set_page_config(page_title="LexTchad", page_icon="⚖️", layout="wide")

# ---------------------------------------------------------------- état
DEFAUTS = {
    "chat_historique": [],
    "analyse_resultat": None,
    "analyse_nom_fichier": None,
    "acte_resultat": None,
    "acte_type": None,
}
for cle, valeur in DEFAUTS.items():
    if cle not in st.session_state:
        st.session_state[cle] = valeur

# ---------------------------------------------------------------- barre latérale
with st.sidebar:
    st.title("⚖️ LexTchad")
    st.caption("Droit OHADA & tchadien — Claude propose, l'avocat valide.")

    cle_api = st.text_input(
        "Clé API Anthropic",
        type="password",
        help="Créez votre clé sur console.anthropic.com — elle reste sur votre machine.",
    )
    dossier_client = st.text_input(
        "Dossier / client en cours",
        placeholder="Ex. : Sté SAHEL DISTRIBUTION c/ TALIA SARL",
    )

    mongo_uri = st.text_input(
        "URI MongoDB (optionnel)",
        value=os.environ.get("MONGODB_URI", ""),
        type="password",
        help="Laissez vide pour un stockage local des dossiers.",
    )
    stockage = storage.Stockage(mongo_uri)
    if stockage.mode == "mongodb":
        st.success("Dossiers : MongoDB connecté")
    elif mongo_uri and stockage.erreur:
        st.warning("MongoDB inaccessible — repli sur le stockage local.")
    else:
        st.caption("Dossiers : stockage local (fichier JSON)")

    st.divider()
    st.caption(
        "⚠️ Outil d'assistance : ne remplace pas l'avis d'un avocat inscrit "
        "au barreau. État du droit : 7 juillet 2026."
    )


def cle_requise() -> bool:
    if not cle_api:
        st.info("Entrez votre clé API Anthropic dans la barre latérale pour utiliser cette fonction.")
        return False
    return True


onglets = st.tabs(
    ["⚖️ Consultation", "📄 Analyse de document", "✍️ Rédaction d'actes", "🗂️ Dossiers", "📚 Textes OHADA"]
)

# ---------------------------------------------------------------- 1. Consultation
with onglets[0]:
    st.subheader("Consultation juridique")
    st.caption(
        "Posez vos questions de droit des affaires : l'assistant identifie le texte "
        "applicable (OHADA ou droit tchadien), cite les articles et les liens officiels."
    )
    for message in st.session_state.chat_historique:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    question = st.chat_input("Ex. : quelles conditions pour une injonction de payer ?")
    if question:
        if cle_requise():
            st.session_state.chat_historique.append({"role": "user", "content": question})
            with st.chat_message("user"):
                st.markdown(question)
            with st.chat_message("assistant"):
                with st.spinner("Recherche dans les Actes uniformes…"):
                    try:
                        reponse = cc.consulter(cle_api, st.session_state.chat_historique)
                        st.markdown(reponse)
                        st.session_state.chat_historique.append(
                            {"role": "assistant", "content": reponse}
                        )
                    except Exception as e:
                        st.error(f"Erreur d'appel à Claude : {e}")

    if st.session_state.chat_historique and st.button("🧹 Nouvelle consultation"):
        st.session_state.chat_historique = []
        st.rerun()

# ---------------------------------------------------------------- 2. Analyse de document
with onglets[1]:
    st.subheader("Analyse de conformité OHADA")
    st.caption(
        "Chargez un contrat, des statuts ou tout acte : vérification des mentions "
        "obligatoires, clauses risquées ou nulles, corrections proposées."
    )
    fichier = st.file_uploader("Document à analyser", type=["pdf", "docx", "txt"])
    contexte = st.text_input(
        "Contexte (optionnel)",
        placeholder="Ex. : nous représentons le bailleur ; le locataire conteste la révision du loyer",
    )
    if fichier is not None and st.button("🔍 Analyser le document") and cle_requise():
        with st.spinner("Lecture et analyse du document…"):
            try:
                texte = documents.lire_document(fichier)
                if len(texte.strip()) < 50:
                    st.warning(
                        "Le texte extrait est très court — si c'est un PDF scanné "
                        "(image), l'extraction directe ne fonctionne pas."
                    )
                else:
                    st.session_state.analyse_resultat = cc.analyser_document(cle_api, texte, contexte)
                    st.session_state.analyse_nom_fichier = fichier.name
            except Exception as e:
                st.error(f"Erreur : {e}")

    if st.session_state.analyse_resultat:
        st.markdown(f"**Document analysé :** {st.session_state.analyse_nom_fichier}")
        st.markdown(st.session_state.analyse_resultat)
        st.download_button(
            "⬇️ Télécharger le rapport d'analyse (Word)",
            data=documents.exporter_docx(
                f"Rapport d'analyse — {st.session_state.analyse_nom_fichier}",
                st.session_state.analyse_resultat,
            ),
            file_name="rapport_analyse_lextchad.docx",
            mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
        )

# ---------------------------------------------------------------- 3. Rédaction d'actes
with onglets[2]:
    st.subheader("Rédaction d'actes et de contrats")
    st.caption(
        "Claude rédige un projet conforme aux Actes uniformes en vigueur ; les "
        "informations manquantes sont signalées [À COMPLÉTER] — jamais inventées."
    )
    type_acte = st.selectbox("Type d'acte", list(connaissances.TYPES_ACTES.keys()))
    details = st.text_area(
        "Détails du dossier",
        height=180,
        placeholder=(
            "Parties (noms, formes sociales, RCCM, adresses), faits, montants, dates, "
            "juridiction, et toute clause particulière souhaitée…"
        ),
    )
    if st.button("✍️ Rédiger le projet d'acte") and cle_requise():
        if not details.strip():
            st.warning("Décrivez d'abord le dossier : parties, faits, montants…")
        else:
            with st.spinner("Rédaction en cours…"):
                try:
                    st.session_state.acte_resultat = cc.rediger_acte(cle_api, type_acte, details)
                    st.session_state.acte_type = type_acte
                except Exception as e:
                    st.error(f"Erreur : {e}")

    if st.session_state.acte_resultat:
        st.warning(connaissances.AVERTISSEMENT)
        st.markdown(st.session_state.acte_resultat)
        st.download_button(
            "⬇️ Télécharger l'acte (Word)",
            data=documents.exporter_docx(
                st.session_state.acte_type or "Projet d'acte", st.session_state.acte_resultat
            ),
            file_name="projet_acte_lextchad.docx",
            mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
        )

# ---------------------------------------------------------------- 4. Dossiers
with onglets[3]:
    st.subheader("Dossiers du cabinet")
    st.caption(f"Stockage actif : {'MongoDB' if stockage.mode == 'mongodb' else 'fichier local'}")

    if st.button("💾 Sauvegarder le travail en cours dans le dossier"):
        if not (
            st.session_state.chat_historique
            or st.session_state.analyse_resultat
            or st.session_state.acte_resultat
        ):
            st.warning("Rien à sauvegarder pour le moment.")
        else:
            stockage.sauvegarder({
                "dossier": dossier_client or "Dossier sans nom",
                "consultation": st.session_state.chat_historique or None,
                "analyse": st.session_state.analyse_resultat,
                "document_analyse": st.session_state.analyse_nom_fichier,
                "acte_type": st.session_state.acte_type,
                "acte": st.session_state.acte_resultat,
            })
            st.success("Travail sauvegardé dans le dossier.")

    travaux = stockage.lister()
    if not travaux:
        st.info("Aucun dossier sauvegardé pour le moment.")
    for t in travaux:
        date_courte = str(t.get("date", ""))[:16].replace("T", " ")
        with st.expander(f"{date_courte} — {t.get('dossier', 'Dossier sans nom')}"):
            if t.get("consultation"):
                st.markdown("**Consultation :**")
                for m in t["consultation"]:
                    role = "Avocat" if m["role"] == "user" else "Assistant"
                    st.markdown(f"*{role} :* {m['content'][:600]}")
            if t.get("analyse"):
                st.markdown(f"**Analyse du document :** {t.get('document_analyse', '')}")
                st.markdown(t["analyse"])
            if t.get("acte"):
                st.markdown(f"**Acte rédigé :** {t.get('acte_type', '')}")
                st.markdown(t["acte"])
            if st.button("🗑️ Supprimer", key=f"del_{t['_id']}"):
                stockage.supprimer(t["_id"])
                st.rerun()

# ---------------------------------------------------------------- 5. Textes OHADA
with onglets[4]:
    st.subheader("Textes OHADA en vigueur (2025-2026)")
    st.caption(
        "Référence intégrée, consultable hors connexion. Liens officiels vers les textes intégraux."
    )
    st.markdown(connaissances.base_connaissance())
