import requests
import os
import json
import re


def search_pdb():
    """Esegue la ricerca su RCSB PDB con i filtri richiesti"""
    query = {
        "query": {
            "type": "group",
            "logical_operator": "and",
            "nodes": [
                {"type": "terminal", "service": "text",
                 "parameters": {"attribute": "rcsb_entry_info.resolution_combined", "operator": "equals",
                                "value": 1.5}},
                {"type": "terminal", "service": "text",
                 "parameters": {"attribute": "rcsb_entry_info.polymer_entity_count", "operator": "equals", "value": 1}},
                {"type": "terminal", "service": "text",
                 "parameters": {"attribute": "rcsb_entry_info.deposited_polymer_entity_instance_count",
                                "operator": "equals", "value": 1}},
                {"type": "terminal", "service": "text",
                 "parameters": {"attribute": "rcsb_entry_info.polymer_entity_count_protein", "operator": "equals",
                                "value": 1}}
            ]
        },
        "request_options": {"paginate": {"start": 0, "rows": 200}},  # Otteniamo più di 100 per filtrare meglio
        "return_type": "entry"
    }

    url = 'https://search.rcsb.org/rcsbsearch/v2/query'
    headers = {'Content-Type': 'application/json'}
    response = requests.post(url, headers=headers, json=query, timeout=10)

    if response.status_code != 200:
        print(f"Errore HTTP {response.status_code}: {response.text}")
        response.raise_for_status()

    data = response.json()
    return [entry['identifier'] for entry in data.get('result_set', [])]


def get_uniprot_mapping(pdb_id):
    """Ottiene l'ID UniProt associato alla proteina PDB"""
    url = f'https://data.rcsb.org/rest/v1/core/polymer_entity/{pdb_id}/1'
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
        return data.get('rcsb_polymer_entity_container_identifiers', {}).get('uniprot_ids', [None])[0]
    except requests.exceptions.RequestException:
        return None


def is_valid_protein(pdb_id):
    """Verifica se la proteina è un dominio o subunità attraverso annotazioni, descrizioni, nomi e ID"""
    # Filtra ID che seguono il formato comune dei domini
    if re.match(r'^[0-9][A-Z]{3}$', pdb_id):
        print(f"Escluso {pdb_id} - Possibile dominio identificato dal pattern dell'ID")
        return False

    url = f'https://data.rcsb.org/rest/v1/core/polymer_entity/{pdb_id}/1'
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
        annotation = data.get("rcsb_polymer_entity", {}).get("annotation_class", "").lower()
        description = data.get("rcsb_polymer_entity", {}).get("pdbx_description", "").lower()
        polymer_name = data.get("rcsb_polymer_entity", {}).get("rcsb_polymer_name", "").lower()

        # Verifica che non sia un dominio o subunità
        if "domain" in annotation or "subunit" in annotation or "domain" in description or "subunit" in description or "domain" in polymer_name or "subunit" in polymer_name:
            print(f"Escluso {pdb_id} - Dominio/Subunità rilevato dalle annotazioni")
            return False

        return True
    except requests.exceptions.RequestException:
        return False


def filter_unique_proteins(pdb_ids):
    """Filtra gli ID PDB per evitare duplicati della stessa proteina con ligandi diversi e proteine non valide"""
    unique_proteins = {}
    filtered_pdb_ids = []
    for pdb_id in pdb_ids:
        if is_valid_protein(pdb_id):
            uniprot_id = get_uniprot_mapping(pdb_id)
            if uniprot_id and uniprot_id not in unique_proteins:
                unique_proteins[uniprot_id] = pdb_id
                filtered_pdb_ids.append(pdb_id)
        # Interrompiamo quando arriviamo a 100 proteine valide
        if len(filtered_pdb_ids) >= 100:
            break
    return filtered_pdb_ids


def download_fasta(pdb_ids, save_dir):
    """Scarica le sequenze FASTA in un unico file"""
    fasta_file_path = os.path.join(save_dir, 'proteins.fasta')
    os.makedirs(save_dir, exist_ok=True)
    with open(fasta_file_path, 'w') as fasta_file:
        for pdb_id in pdb_ids:
            url = f'https://www.rcsb.org/fasta/entry/{pdb_id}'
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            fasta_file.write(response.text + '\n')


def download_pdb(pdb_ids, save_dir):
    """Scarica le strutture PDB"""
    os.makedirs(save_dir, exist_ok=True)
    for pdb_id in pdb_ids:
        url = f'https://files.rcsb.org/download/{pdb_id}.pdb'
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        file_path = os.path.join(save_dir, f'{pdb_id}.pdb')
        with open(file_path, 'w') as file:
            file.write(response.text)


# Directory di salvataggio
save_dir = "../PDB/fasta_pdb_files"  # Sostituisci con il percorso desiderato
if not os.path.exists(save_dir):
    os.makedirs(save_dir)

# Eseguire la ricerca e il filtraggio
try:
    pdb_ids = search_pdb()
    print(f'Trovati {len(pdb_ids)} ID PDB iniziali.')
    pdb_ids = filter_unique_proteins(pdb_ids)  # Filtra per ID UniProt per evitare duplicati e domini/subunità
    print(f'Dopo il filtro, rimangono {len(pdb_ids)} proteine uniche.')
except requests.exceptions.RequestException as e:
    print(f'Errore di connessione: {e}')
    pdb_ids = []

if pdb_ids:
    try:
        download_fasta(pdb_ids, save_dir)
        print(f'Scaricato file FASTA con {len(pdb_ids)} sequenze.')
    except Exception as e:
        print(f'Errore nel download del file FASTA: {e}')

    try:
        download_pdb(pdb_ids, save_dir)
        print(f'Scaricate {len(pdb_ids)} strutture PDB.')
    except Exception as e:
        print(f'Errore nel download dei file PDB: {e}')
