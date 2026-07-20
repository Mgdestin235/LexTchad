"""Lecture (PDF, DOCX, TXT) et export Word des documents de LexTchad."""

import io
import re

import connaissances


def lire_document(fichier) -> str:
    """Extrait le texte d'un fichier uploadé (PDF, DOCX ou TXT)."""
    nom = fichier.name.lower()
    if nom.endswith(".pdf"):
        from pypdf import PdfReader

        lecteur = PdfReader(fichier)
        return "\n".join(page.extract_text() or "" for page in lecteur.pages)
    if nom.endswith(".docx"):
        from docx import Document

        doc = Document(fichier)
        return "\n".join(p.text for p in doc.paragraphs)
    return fichier.read().decode("utf-8", errors="replace")


def _ajouter_paragraphe(doc, ligne: str):
    """Convertit une ligne markdown simple en paragraphe Word (gras **...**)."""
    p = doc.add_paragraph()
    for morceau in re.split(r"(\*\*.+?\*\*)", ligne):
        if morceau.startswith("**") and morceau.endswith("**"):
            p.add_run(morceau[2:-2]).bold = True
        elif morceau:
            p.add_run(morceau)


def exporter_docx(titre: str, contenu: str) -> bytes:
    """Convertit un texte markdown simple en document Word (.docx)."""
    from docx import Document

    doc = Document()
    doc.add_heading(titre, level=0)

    for brute in contenu.split("\n"):
        ligne = brute.rstrip()
        if not ligne.strip():
            continue
        if ligne.startswith("### "):
            doc.add_heading(ligne[4:].strip(), level=3)
        elif ligne.startswith("## "):
            doc.add_heading(ligne[3:].strip(), level=2)
        elif ligne.startswith("# "):
            doc.add_heading(ligne[2:].strip(), level=1)
        elif ligne.lstrip().startswith(("- ", "• ", "* ")):
            doc.add_paragraph(ligne.lstrip()[2:].strip().replace("**", ""), style="List Bullet")
        else:
            _ajouter_paragraphe(doc, ligne)

    doc.add_paragraph()
    note = doc.add_paragraph()
    note.add_run(connaissances.AVERTISSEMENT).italic = True

    tampon = io.BytesIO()
    doc.save(tampon)
    return tampon.getvalue()
