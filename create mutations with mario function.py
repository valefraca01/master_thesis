import pandas as pd
import random
import numpy as np

# Funzione per generare le mutazioni
def mutate_sequence(seq, mutation_rate, alphabet):
    alphabet = set(alphabet)
    number_of_new_residues = round(len(seq) * mutation_rate)
    indices_to_change = np.random.choice(len(seq), number_of_new_residues, replace=False).tolist()
    new_seq = list(seq)

    for index in indices_to_change:
        new_seq[index] = random.choice(list(alphabet - set(seq[index])))

    return "".join(new_seq)

# Funzione per generare il CSV con le mutazioni
def generate_mutated_csv(input_csv, output_csv, alphabet):
    # Carica il file CSV con le sequenze originali
    df = pd.read_csv(input_csv)

    # Lista per memorizzare le sequenze mutate
    mutated_sequences = []

    # Iterare su ogni sequenza
    for index, row in df.iterrows():
        sequence = row['Sequence']
        protein_id = row['ID']  # ID della proteina

        # Aggiungi la proteina originale solo una volta
        mutated_sequences.append([protein_id, sequence])

        # Per ogni tipo di mutazione, generiamo 100 versioni mutate per ogni percentuale
        for mutation_percentage in range(5, 101, 5):  # Percentuale di sostituzione da 5 a 100 in passi di 5
            # Creare 100 ripetizioni per ogni mutazione
            for i in range(100):  # 100 ripetizioni
                mutated_sequence = mutate_sequence(sequence, mutation_percentage / 100, alphabet)
                mutation_id = f"RS{mutation_percentage}_{i + 1}"
                mutated_sequences.append([mutation_id, mutated_sequence])

    # Creare un DataFrame con le sequenze mutate
    mutated_df = pd.DataFrame(mutated_sequences, columns=['ID', 'Sequence'])

    # Salvare il DataFrame in un nuovo file CSV
    mutated_df.to_csv(output_csv, index=False)

alphabet = "ACDEFGHIKLMNPQRSTVWY"  # Alfabeto standard degli amminoacidi
input_csv = "../proteine_artefatte/sostituzione_proteina_vera/proteina_vera/SerThr_kinase.csv"  # Percorso al file CSV contenente le sequenze originali
output_csv = "../proteine_artefatte/sostituzione_proteina_vera/SerThr_kinase_diff_function_second_time.csv"  # Percorso al file CSV dove salvare le sequenze mutate

# Genera le mutazioni e salva nel CSV
generate_mutated_csv(input_csv, output_csv, alphabet)
