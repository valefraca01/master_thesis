from Bio import Phylo
import pandas as pd
from itertools import combinations

# Carica l'albero filogenetico in formato Newick
Pfam_clan_phylo_tree = Phylo.read("../Pfam/albero_filogenetico_test_PFam_clan.nwk", "newick")

# Estrai gli ID delle proteine (rimuovendo eventuali label)
protein_ids = []
for clade in Pfam_clan_phylo_tree.find_clades():
    # Solo se il clade è terminale (cioè rappresenta una proteina)
    if clade.is_terminal():
        # Verifica se il clade ha un nome
        if clade.name:
            # Estrai solo l'ID, ignorando il label
            protein_ids.append(clade.name.split("_")[0])  # questo split mi da problemi, ho fatto senza
        else:
            # Gestisci i cladi senza nome se necessario (ad esempio, assegnando un nome generico)
            protein_ids.append("Unknown")

print("ID delle proteine nell'albero:", protein_ids)

# Crea tutte le combinazioni non ridondanti di ID
protein_pairs = list(combinations(protein_ids, 2))

# Calcola la distanza evolutiva per ogni coppia di proteine
evolutionary_distances = [Pfam_clan_phylo_tree.distance(pair[0], pair[1]) for pair in protein_pairs]

# Crea un DataFrame per salvare i risultati
evolutionary_df = pd.DataFrame({
    'id1': [pair[0] for pair in protein_pairs],
    'id2': [pair[1] for pair in protein_pairs],
    'evolutionary_distance': evolutionary_distances
})

# Salva i risultati in un file CSV
evolutionary_df.to_csv("../Pfam/evolutionary_distances.csv", index=False)

# Visualizza i primi risultati
print(evolutionary_df.head())
