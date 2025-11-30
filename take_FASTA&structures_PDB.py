import requests
import os

# ✅ CONFIGURAZIONE
pdb_ids = [
    "1A06", "1A9U", "1AQ1", "1B38", "1B39", "1BKX", "1BL6", "1BL7", "1BMK", "1BX6",
    "1CKP", "1CSN", "1DAW", "1DAY", "1DI8", "1DI9", "1DM2", "1E1V", "1E1X", "1F0Q",
    "1FOT", "1FVT", "1G5S", "1GIH", "1GII", "1GIJ", "1GOL", "1GZ8", "1GZK", "1GZN",
    "1GZO", "1H00", "1H01", "1H07", "1H08", "1H0V", "1H0W", "1H1W", "1HCK", "1HCL",
    "1HOW", "1IA8", "1IAN", "1IG1", "1JAM", "1JKK", "1JKL", "1JKS", "1JNK", "1JSV",
    "1JVP", "1KE5", "1KE6", "1KE7", "1KE8", "1KE9", "1KOA", "1KV1", "1KV2", "1LP4",
    "1LPU", "1LR4", "1M2P", "1M2Q", "1M2R", "1M7Q", "1MQ4", "1MRV", "1MRY", "1MUO",
    "1NA7", "1NY3", "1O6Y", "1OIQ", "1OIR", "1OIT", "1OKY", "1OKZ", "1OL6", "1OL7",
    "1OM1", "1OUK", "1OUY", "1OVE", "1OZ1", "1P2A", "1P4F", "1PF8", "1PHK", "1PJK",
    "1PME", "1PMN", "1PMU", "1PMV", "1PW2", "1PXI", "1PXJ", "1PXK", "1PXL", "1PXM"
]

output_folder = '../PDB/Interpro_fam/PF00069'
fasta_output_file = os.path.join(output_folder, 'ProteinKinase_fasta.fasta')

# ✅ CREA LE CARTELLE
os.makedirs(output_folder, exist_ok=True)


# ✅ FUNZIONE PER SCARICARE FILE PDB
def download_pdb(pdb_id, save_folder):
    url = f'https://files.rcsb.org/download/{pdb_id}.pdb'
    response = requests.get(url)

    if response.status_code == 200:
        pdb_path = os.path.join(save_folder, f"{pdb_id}.pdb")
        with open(pdb_path, 'w') as pdb_file:
            pdb_file.write(response.text)
        print(f"✅ Scaricato PDB: {pdb_id}")
    else:
        print(f"⚠️ Errore PDB per {pdb_id}: {response.status_code}")


# ✅ FUNZIONE PER SCARICARE FASTA
def fetch_fasta(pdb_id):
    url = f'https://www.rcsb.org/fasta/entry/{pdb_id}'
    response = requests.get(url)

    if response.status_code == 200:
        print(f"✅ Scaricato FASTA per {pdb_id}")
        return response.text
    else:
        print(f"⚠️ Errore FASTA per {pdb_id}: {response.status_code}")
        return None


# ✅ MAIN SCRIPT
all_fasta_sequences = []

for pdb_id in pdb_ids:
    pdb_id = pdb_id.strip().upper()  # Sicurezza: rimuove spazi e assicura maiuscolo

    # Scarica il file PDB
    download_pdb(pdb_id, output_folder)

    # Scarica il file FASTA e aggiungilo alla lista
    fasta_sequence = fetch_fasta(pdb_id)
    if fasta_sequence:
        all_fasta_sequences.append(fasta_sequence)

# ✅ SALVA IL FILE FASTA COMBINATO
with open(fasta_output_file, 'w') as combined_fasta:
    combined_fasta.writelines(all_fasta_sequences)

print("\n✅ Download completato!")
print(f"File FASTA combinato: {fasta_output_file}")
print(f"PDB files salvati in: {output_folder}")
