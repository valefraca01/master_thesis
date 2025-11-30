import pandas as pd
import random
import numpy as np

# Funzione per generare le inserzioni randomiche
def insert_random_amino_acids(seq, insertion_rate, alphabet):
    alphabet = set(alphabet)
    number_of_new_residues = round(len(seq) * insertion_rate)
    indices_to_insert = np.random.choice(len(seq), number_of_new_residues, replace=False).tolist()
    new_seq = list(seq)

    for index in indices_to_insert:
        new_seq.insert(index, random.choice(list(alphabet)))  # Inserisci amminoacidi casuali

    return "".join(new_seq)

# Funzione per generare il CSV con le inserzioni randomiche
def generate_inserted_csv(input_csv, output_csv, alphabet):
    # Carica il file CSV con le sequenze originali
    df = pd.read_csv(input_csv)

    # Lista per memorizzare le sequenze con inserzioni
    inserted_sequences = []

    # Iterare su ogni sequenza
    for index, row in df.iterrows():
        sequence = row['Sequence']
        protein_id = row['ID']  # ID della proteina

        # Aggiungi la proteina originale solo una volta
        inserted_sequences.append([protein_id, sequence])

        # Per ogni tipo di inserzione, generiamo 100 versioni mutate per ogni percentuale
        for insertion_percentage in range(5, 101, 5):  # Percentuale di inserzione da 5 a 100 in passi di 5
            # Creare 100 ripetizioni per ogni inserzione
            for i in range(100):  # 100 ripetizioni
                inserted_sequence = insert_random_amino_acids(sequence, insertion_percentage / 100, alphabet)
                mutation_id = f"RI{insertion_percentage}_{i + 1}"
                inserted_sequences.append([mutation_id, inserted_sequence])

    # Creare un DataFrame con le sequenze con inserzioni
    inserted_df = pd.DataFrame(inserted_sequences, columns=['ID', 'Sequence'])

    # Salvare il DataFrame in un nuovo file CSV
    inserted_df.to_csv(output_csv, index=False)

alphabet = "ACDEFGHIKLMNPQRSTVWY"  # Alfabeto standard degli amminoacidi
input_csv = '../proteine_artefatte/sostituzione_proteina_vera/proteina_vera/deoxyribonuclease.csv'  # Percorso al file CSV contenente le sequenze originali
output_csv = '../proteine_artefatte/deossi_insertion_muts.csv'  # Percorso al file CSV dove salvare le sequenze con inserzioni

# Genera le inserzioni e salva nel CSV
generate_inserted_csv(input_csv, output_csv, alphabet)
