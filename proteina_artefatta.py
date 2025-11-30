import random
import csv


# Funzione per generare una sequenza proteica casuale di 300 aminoacidi
def generate_protein_sequence(length=300):
    amino_acids = ['A', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'K', 'L', 'M', 'N', 'P', 'Q', 'R', 'S', 'T', 'V', 'W', 'Y']
    return ''.join(random.choice(amino_acids) for _ in range(length))


# Funzione per creare le mutazioni
def create_mutation(sequence, mutation_type, percentage, mutation_size=30):
    # Calcolare la posizione di inizio della regione da modificare (porzione finale)
    region_start = int(len(sequence) * (1 - percentage / 100))  # Inizio della regione da mutare
    region_end = len(sequence)  # Fine della proteina (sempre 300 amminoacidi)

    # Estrarre la regione finale da mutare
    region_to_mutate = sequence[region_start:region_end]

    if mutation_type == 'I':  # Inserzione
        # Creare una sequenza di inserzione di lunghezza 'mutation_size'
        insertion = ''.join(random.choice('ACDEFGHIKLMNPQRSTVWY') for _ in range(mutation_size))
        # Inserire la sequenza di inserzione in una posizione casuale all'interno della regione selezionata
        insertion_position = random.randint(0, len(region_to_mutate))
        mutated_region = region_to_mutate[:insertion_position] + insertion + region_to_mutate[insertion_position:]
    elif mutation_type == 'D':  # Delezione
        # Rimuovere 20 aminoacidi dalla regione selezionata in modo casuale
        deletion_start = random.randint(0, len(region_to_mutate) - mutation_size)
        mutated_region = region_to_mutate[:deletion_start] + region_to_mutate[deletion_start + mutation_size:]
    else:
        mutated_region = region_to_mutate  # Nessuna modifica

    # Restituire la proteina mutata (la parte non mutata rimane invariata)
    mutated_protein = sequence[:region_start] + mutated_region
    return mutated_protein


# Funzione per generare il CSV con le proteine
def generate_protein_csv():
    # Creare la proteina templato (P1)
    template_protein = generate_protein_sequence()

    # Inizializzare una lista per i dati da scrivere nel CSV
    proteins = []

    # Aggiungere la proteina templato
    proteins.append({"ID": "P1", "sequence": template_protein})

    # Generare le mutazioni per le varie porzioni finali
    percentages = [50, 40, 30, 20, 10]
    for p in percentages:
        for mutation_type in ['I', 'D']:  # I = Inserzione, D = Delezione
            mutation_id = f"P1M{p}{mutation_type}30"  # Aggiunto '20' per indicare la dimensione della mutazione
            mutated_sequence = create_mutation(template_protein, mutation_type, p)  # Mutazione di 20 AA
            proteins.append({"ID": mutation_id, "sequence": mutated_sequence})

    # Scrivere nel CSV
    with open('../proteine_artefatte/fake_proteins_30.csv', mode='w', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=["ID", "sequence"])
        writer.writeheader()
        writer.writerows(proteins)

    print("CSV generato con successo!")


# Esegui la generazione del CSV
generate_protein_csv()
