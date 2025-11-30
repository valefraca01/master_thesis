from Bio import SeqIO
import pandas as pd
import re

# Carica il file FASTA
fasta_file_path = '../proteine_artefatte/sostituzione_proteina_vera/proteina_vera/A8MQ03.fasta'  # Sostituisci con il percorso del tuo file FASTA

# Leggi il file FASTA
records = SeqIO.parse(fasta_file_path, "fasta")

# Estrai ID e sequenza
data = []
for record in records:
    # Estrazione dell'ID tra i simboli '|'
    match = re.search(r'\|([^|]+)\|', record.id)
    if match:
        id_extracted = match.group(1)  # Ottieni il testo tra i simboli '|'
    else:
        id_extracted = record.id  # Se non ci sono '|' nell'ID, prendi l'intero ID

    data.append([id_extracted, str(record.seq)])

# Crea un DataFrame con pandas
df = pd.DataFrame(data, columns=['ID', 'Sequence'])

# Salva il risultato in un file CSV
df.to_csv('Cys_rich_tail.csv', index=False)

print("File CSV creato correttamente.")
