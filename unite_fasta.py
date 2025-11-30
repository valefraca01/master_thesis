import os
import pandas as pd
import glob

def unisci_fasta_con_pandas(directory, output_file):
    # Usa glob per ottenere tutti i file .fasta nella directory
    file_paths = glob.glob(os.path.join(directory, "*.fasta"))

    # Lista per contenere i dati dei file
    fasta_data = []

    # Scorri tutti i file trovati
    for file_path in file_paths:
        with open(file_path, 'r') as f:
            # Leggi il contenuto del file
            file_content = f.read()
            fasta_data.append(file_content)

    # Crea un DataFrame pandas dai dati
    df = pd.DataFrame(fasta_data, columns=["FASTA"])

    # Scrivi il DataFrame nel file di output come un unico file FASTA
    with open(output_file, 'w') as output_fasta:
        output_fasta.write("\n".join(df['FASTA']))

    print(f"Unione completata! Il file di output è stato salvato come '{output_file}'.")

# Esempio di utilizzo
directory = '../PDB/fasta_pdb_files'  # Sostituisci con il percorso della tua directory
output_file = '../PDB/fasta_pdb_files/file_unico_PDB.fasta'  # Sostituisci con il nome desiderato per il file di output
unisci_fasta_con_pandas(directory, output_file)
