import pandas as pd

# Carica il file TSV
input_file = "../p-loop_NTPase.tsv"  # Path del file che voglio convertire. La cartella di riferimento
output_file = "p-loop_NTPase_convertito.csv"  # Sostituisco con il nome del file CSV che vuoi creare

# Leggi il file TSV con pandas
df = pd.read_csv(input_file, sep="\t")

# Salva il DataFrame come CSV
df.to_csv(output_file, index=False)  # index=False per non salvare l'indice come colonna

print(f"File TSV convertito in CSV: {output_file}")
