import pandas as pd

def merge_csv_to_csv_and_fasta(csv_files, output_csv, output_fasta):
    """
    Unisce più file CSV in un unico file CSV con ordine casuale e genera un file FASTA sequenziale.

    Args:
        csv_files (list of str): Lista dei file CSV da leggere.
        output_csv (str): Percorso del file CSV di output.
        output_fasta (str): Percorso del file FASTA di output.
    """
    # Legge e concatena i file CSV
    dataframes = [pd.read_csv(csv_file) for csv_file in csv_files]
    merged_csv = pd.concat(dataframes, ignore_index=True)

    # Scramble casuale per il file CSV
    randomized_csv = merged_csv.sample(frac=1, random_state=42).reset_index(drop=True)

    # Salva il file CSV ordinato casualmente
    randomized_csv.to_csv(output_csv, index=False)
    print(f"File CSV unito e casuale salvato come: {output_csv}")

    # Scrive il file FASTA in ordine sequenziale
    with open(output_fasta, 'w') as fasta_file:
        for _, row in merged_csv.iterrows():
            fasta_file.write(f">{row['ID']}|{row['label']}\n{row['Sequence']}\n")
    print(f"File FASTA generato salvato come: {output_fasta}")


# Configurazione
AB_hydrolase_campionato= r"..\Pfam\Pfam_campionati_csv\AB_hydrolase_CL0028.csv"
His_kinase_campionato= r"..\Pfam\Pfam_campionati_csv\His_kinase_A_CL0025.csv"
Concanavalin_campionato=  r"..\Pfam\Pfam_campionati_csv\Concanavalin_CL0004.csv"
csv_files = [AB_hydrolase_campionato, His_kinase_campionato, Concanavalin_campionato]
output_csv_unico = r"..\Pfam\Pfam_uniti_fasta_csv\csv_unico.csv"
output_fasta_unico = r"..\Pfam\Pfam_uniti_fasta_csv\fasta_unico.fasta"

# Esegui la funzione
merge_csv_to_csv_and_fasta(csv_files, output_csv_unico, output_fasta_unico)
