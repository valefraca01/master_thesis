import pandas as pd
import random

# Definire gli amminoacidi possibili
amino_acids = ['A', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'K', 'L', 'M', 'N', 'P', 'Q', 'R', 'S', 'T', 'V', 'W', 'Y']


# Funzione per applicare mutazioni a una sequenza
def apply_mutation(sequence, mutation_type, mutation_percentage):
    mutated_sequence = list(sequence)

    # Determinare la lunghezza della zona da mutare
    if mutation_type == 'BS':  # Beginning Substitution (primi 120 AA)
        total_size = 120
        start_idx = 0
    elif mutation_type == 'MS':  # Middle Substitution (120-240 AA)
        total_size = 120
        start_idx = 120
    elif mutation_type == 'ES':  # End Substitution (ultimi 120 AA)
        total_size = 120
        start_idx = 240
    elif mutation_type == 'RS':  # Random Substitution (random nella sequenza)
        total_size = len(sequence)
        start_idx = 0  # Random può avvenire in qualsiasi parte

    # Calcolare il numero di amminoacidi da sostituire in base alla percentuale
    mutation_size = int(total_size * mutation_percentage / 100)

    # Applicare la sostituzione casuale
    positions = random.sample(range(start_idx, start_idx + total_size),
                              mutation_size)  # Estrai 'mutation_size' posizioni casuali
    for pos in positions:
        mutated_sequence[pos] = random.choice(amino_acids)

    return ''.join(mutated_sequence)


# Funzione per generare un file CSV con le mutazioni
def generate_mutated_csv(input_csv, output_csv):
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
        for mutation_type in ['BS', 'MS', 'ES', 'RS']:
            for mutation_percentage in range(5, 101, 5):  # Percentuale di sostituzione da 5 a 100 in passi di 5
                # Creare 100 ripetizioni per ogni mutazione
                for i in range(100):  # 100 ripetizioni
                    mutated_sequence = apply_mutation(sequence, mutation_type, mutation_percentage)
                    # Creare un ID unico per questa mutazione, ad esempio 'BS15_1', 'BS15_2', ..., 'RS100_100'
                    mutation_id = f"{mutation_type}{mutation_percentage}_{i + 1}"
                    mutated_sequences.append([mutation_id, mutated_sequence])

    # Creare un DataFrame con le sequenze mutate
    mutated_df = pd.DataFrame(mutated_sequences, columns=['ID', 'Sequence'])

    # Salvare il DataFrame in un nuovo file CSV
    mutated_df.to_csv(output_csv, index=False)


# Esempio di utilizzo
generate_mutated_csv('../proteine_artefatte/sostituzione_proteina_vera/proteina_vera/deoxyribonuclease.csv', '../proteine_artefatte/sostituzione_proteina_vera/deoxyribonuclease_mut_percentage_til_100.csv')
