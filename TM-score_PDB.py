import pandas as pd
import subprocess
import os
from itertools import combinations
from tqdm import tqdm  # ✅ IMPORTA tqdm

def run_usalign(query_pdb, subject_pdb, usalign_exe):
    cmd = [usalign_exe, query_pdb, subject_pdb]
    process = subprocess.run(cmd, capture_output=True, text=True)
    output = process.stdout

    # Estrai il TM-score e l'allineamento dall'output
    tm_score = None
    aligned_length = None

    for line in output.splitlines():
        if line.startswith("TM-score=") or "TM-score =" in line:
            tm_score = float(line.split('=')[1].split()[0])
        if "Aligned length" in line:
            aligned_length = int(line.split('=')[1].split()[0].replace(',', ''))

    return tm_score, aligned_length


def batch_usalign(directory_with_pdbs, usalign_exe, output_csv):
    pdb_files = [f for f in os.listdir(directory_with_pdbs) if f.endswith('.pdb')]
    pdb_paths = [os.path.join(directory_with_pdbs, pdb) for pdb in pdb_files]

    results = []

    # Genera tutte le coppie non ridondanti
    all_pairs = list(combinations(pdb_paths, 2))
    print(f"\n🔄 Avvio di {len(all_pairs)} allineamenti pairwise...\n")

    # tqdm per la barra di caricamento
    for query, subject in tqdm(all_pairs, desc="Allineamenti in corso", unit="pair"):
        query_name = os.path.splitext(os.path.basename(query))[0].upper()
        subject_name = os.path.splitext(os.path.basename(subject))[0].upper()

        # Opzionale: messaggio specifico per ogni confronto
        # print(f"Aligning {query_name} vs {subject_name}...")

        tm_score, aligned_length = run_usalign(query, subject, usalign_exe)

        if tm_score is not None and aligned_length is not None:
            results.append({
                'Query': query_name,
                'Subject': subject_name,
                'TM-score': tm_score,
                'Aligned length': aligned_length
            })
        else:
            print(f"⚠️ Failed alignment: {query_name} vs {subject_name}")

    # Crea il DataFrame e salva il CSV
    df = pd.DataFrame(results)
    df.to_csv(output_csv, index=False)
    print(f"\n✅ Allineamenti completati. Risultati salvati in {output_csv}")


# CONFIGURAZIONE
usalign_exe = r"../PDB/USalign/USalign" #questo è l'eseguibile per linux che ho caricato su Ercole
directory_with_pdbs = r'../PDB/Interpro_fam/pdb_di_PF00005_e_PF00069'
output_csv = r'../PDB/Interpro_fam/Interpro_TM_score.csv'

# LANCIO
batch_usalign(directory_with_pdbs, usalign_exe, output_csv)
