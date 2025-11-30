import pandas as pd


# Funzione per leggere il test.csv e scriverlo in fasta (serve per run_needle)
def csv_to_fasta(csv_file, fasta_file):
    # Legge il CSV usando pandas
    df = pd.read_csv(csv_file)

    # Apre il file FASTA per la scrittura
    with open(fasta_file, mode='w') as fasta:
        for _, row in df.iterrows():
            # Ogni riga del CSV ha un ID e una sequenza
            sequence_id = row['ID']
            sequence = row['Sequence']

            # Scrive nel file FASTA
            fasta.write(f">{sequence_id} | {row['label']}\n")
            fasta.write(f"{sequence}\n")


# Usa la funzione con il file CSV e il nome del file FASTA di destinazione
csv_file = r"..\Pfam\Pfam_set\test.csv"
fasta_file = r"..\Pfam\Pfam_set\test.fasta"

csv_to_fasta(csv_file, fasta_file)
