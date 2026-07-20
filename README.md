# ⚖️ LexTchad

**Assistant juridique IA pour les cabinets d'avocats du Tchad** — droit des
affaires OHADA et droit tchadien. Claude propose, l'avocat valide.

Base de connaissance intégrée : état du droit OHADA au 7 juillet 2026 (tous les
Actes uniformes en vigueur, avec versions exactes et liens officiels).

## Fonctionnalités

| Onglet | Ce qu'il fait |
|---|---|
| ⚖️ Consultation | Questions de droit : texte applicable (OHADA / national), articles cités, liens officiels |
| 📄 Analyse de document | Contrats, statuts, actes (PDF, Word, TXT) : conformité, clauses risquées, corrections — rapport Word téléchargeable |
| ✍️ Rédaction d'actes | Mise en demeure, injonction de payer, statuts SARL, bail professionnel, cautionnement, contrats — export Word |
| 🗂️ Dossiers | Sauvegarde du travail par dossier/client dans MongoDB (ou en local) |
| 📚 Textes OHADA | Référence complète consultable hors connexion |

## Installation (sur n'importe quel PC Windows)

1. Téléchargez le projet : bouton vert **Code → Download ZIP** sur GitHub
   (ou `git clone https://github.com/Mgdestin235/LexTchad.git`)
2. Décompressez le dossier où vous voulez
3. Double-cliquez sur **`install.bat`** : le script installe Python si besoin,
   toutes les dépendances, et crée un raccourci **LexTchad** sur le bureau
4. Lancez depuis le raccourci du bureau, entrez votre clé API Anthropic
   (console.anthropic.com) dans la barre latérale

## Utilisation sur téléphone Android 📱

1. Sur le PC, lancez **`Lancer_LexTchad_Telephone.bat`** : il affiche une adresse
   et un QR code
2. Connectez le téléphone au **même Wi-Fi** que le PC, scannez le QR code
3. Menu Chrome **⋮ → « Ajouter à l'écran d'accueil »** : LexTchad s'installe
   comme une application avec sa propre icône

## Base de données MongoDB 🗄️

L'onglet **Dossiers** sauvegarde le travail (consultations, analyses, actes) :

- **Sans configuration** : stockage local (`historique_local.json`)
- **Avec MongoDB** : collez votre URI dans la barre latérale ou définissez
  `MONGODB_URI`. Compatible MongoDB local et Atlas cloud.
  Base : `lextchad`, collection : `dossiers`.

## ⚠️ Avertissement important

LexTchad est un **outil d'assistance** : ses réponses et projets d'actes ne
remplacent pas l'avis d'un avocat inscrit au barreau. Relecture et validation
par un professionnel obligatoires avant toute signature ou tout contentieux.
L'état du droit intégré est arrêté au 7 juillet 2026 — vérifiez sur
[ohada.org](https://www.ohada.org) qu'aucune révision postérieure n'est intervenue.

## Architecture

- `app.py` — interface Streamlit (5 onglets)
- `connaissances.py` — base de connaissance OHADA + prompt système
- `claude_client.py` — appels au modèle Claude (consultation, analyse, rédaction)
- `documents.py` — lecture PDF/DOCX/TXT, export Word
- `storage.py` — dossiers MongoDB avec repli JSON local
- `droit_ohada_tchad.md` — état du droit OHADA 2025-2026
