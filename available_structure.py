import requests

# Nome del file con gli ID UniProt
INPUT_FILE = "../Pfam/Pfam_set/ID_test.txt"

# Liste di database strutturali noti
STRUCTURE_DATABASES = {"AlphaFoldDB"}


def has_structure(uniprot_id):
    """Verifica se un ID UniProt ha una struttura disponibile"""
    url = f"https://rest.uniprot.org/uniprotkb/{uniprot_id}.json"
    response = requests.get(url)

    if response.status_code != 200:
        return False  # Se c'è un errore, assume che non ci siano strutture

    data = response.json()

    # Controlla se ci sono riferimenti a database di strutture
    return any(xref["database"] in STRUCTURE_DATABASES for xref in data.get("uniProtKBCrossReferences", []))


def main():
    """Conta quanti ID UniProt hanno strutture disponibili e stampa quelli senza"""
    with open(INPUT_FILE, "r") as file:
        uniprot_ids = [line.strip() for line in file]

    total = len(uniprot_ids)
    no_structure_ids = [uniprot_id for uniprot_id in uniprot_ids if not has_structure(uniprot_id)]

    print(f"\n🔍 Totale ID UniProt analizzati: {total}")
    print(f"✅ ID con struttura disponibile: {total - len(no_structure_ids)}")
    print(f"❌ ID senza struttura: {len(no_structure_ids)}")

    # Stampa gli ID che non hanno strutture
    if no_structure_ids:
        print("\n❗ Proteine senza struttura:")
        for uniprot_id in no_structure_ids:
            print(uniprot_id)


if __name__ == "__main__":
    main()
