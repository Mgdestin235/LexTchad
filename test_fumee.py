import io

import claude_client
import connaissances
import documents
import storage

print("imports OK, base:", len(connaissances.base_connaissance()), "caracteres")

octets = documents.exporter_docx("Test", "# Titre\n\nParagraphe avec **gras**.\n- puce 1\n- puce 2")
print("docx:", len(octets), "octets")

s = storage.Stockage()
i = s.sauvegarder({"dossier": "test", "acte": "x"})
print("stockage:", s.mode, "-", len(s.lister()), "element(s)")
s.supprimer(i)
print("apres suppression:", len(s.lister()))


class F(io.BytesIO):
    name = "essai.txt"


f = F("Contrat de bail entre les parties...".encode())
print("lecture txt:", documents.lire_document(f)[:30])
print("types actes:", len(connaissances.TYPES_ACTES))
