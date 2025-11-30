import pandas as pd
import os

def convert_csv_to_txt(csv_files, output_folders, txt_outputs):
    for csv_file, output_folder, txt_filename in zip(csv_files, output_folders, txt_outputs):
        # Crea la cartella di output specifica se non esiste
        os.makedirs(output_folder, exist_ok=True)

        # Percorso completo del file di output
        txt_file_path = os.path.join(output_folder, txt_filename)

        # Legge il file CSV
        df = pd.read_csv(csv_file)

        # Estrai solo la colonna 'sequenza' e salvala in un file txt
        df['ID'].to_csv(txt_file_path, index=False, header=False)

        print(f"File creato: {txt_file_path}")

# Lista dei file CSV in input
csv_files = ["../Pfam/Pfam_set/test.csv"]

# Liste delle cartelle di output (una per ogni file)
output_folders = ["../Pfam/Pfam_set"]

# Lista personalizzata dei file TXT in output
txt_outputs = ["ID_test.csv"]

# Esegui la conversione
convert_csv_to_txt(csv_files, output_folders, txt_outputs)

INPUT_FILE = "../Pfam/Pfam_set/ID_test.csv"

