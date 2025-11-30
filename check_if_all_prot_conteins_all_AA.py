import pandas as pd

# Lista degli amminoacidi standard
amino_acids = set("ACDEFGHIKLMNPQRSTVWY")

# Funzione per controllare la presenza di tutti gli amminoacidi in una sequenza
def check_amino_acids(sequence):
    return amino_acids.issubset(set(sequence))

# Carica il file CSV
df = pd.read_csv('../Pfam/Pfam_set/test.csv')

# Aggiungi una colonna per il controllo delle sequenze
df['Valid_Sequence'] = df['Sequence'].apply(check_amino_acids)

# Salva il file con i risultati
df.to_csv('file_with_validation.csv', index=False)

# Visualizza il risultato
print(df[['Sequence', 'Valid_Sequence']])
