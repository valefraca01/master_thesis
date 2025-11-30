import os
import pandas as pd

# ✅ CONFIGURA LE DIRECTORY
dir_label1_ABCTrasporter = '../PDB/Interpro_fam/PF00005/'  # Directory per label 1
dir_label2_ProteinKinase = '../PDB/Interpro_fam/PF00069'  # Directory per label 2


# ✅ FUNZIONE PER LEGGERE I FILE FASTA E ASSEGNARE IL LABEL
def parse_fasta_from_dir(directory, label):
    records = []

    for filename in os.listdir(directory):
        if not filename.endswith('.fasta') and not filename.endswith('.fa'):
            continue  # ignora file non fasta

        fasta_path = os.path.join(directory, filename)

        with open(fasta_path, 'r') as file:
            lines = file.readlines()

            for i, line in enumerate(lines):
                if line.startswith('>'):
                    # Prendi l'ID tra ">" e "_"
                    id_full = line.strip()[1:]
                    id_split = id_full.split("_")[0]

                    # Supponiamo che la sequenza sia alla riga successiva
                    if i + 1 < len(lines):
                        sequence = lines[i + 1].strip()
                        records.append({
                            'ID': id_split,
                            'label': label,
                            'Sequence': sequence
                        })

    return records


# ✅ PARSING DELLE DUE CLASSI
records_label_1 = parse_fasta_from_dir(dir_label1_ABCTrasporter, label=1)
records_label_2 = parse_fasta_from_dir(dir_label2_ProteinKinase, label=2)

# ✅ COMBINA I RISULTATI
all_records = records_label_1 + records_label_2

# ✅ CREA UN DATAFRAME
df = pd.DataFrame(all_records)

# ✅ MESCOLA CASUALMENTE LE RIGHE
df_shuffled = df.sample(frac=1, random_state=42).reset_index(drop=True)

# ✅ SALVA IN CSV
output_csv = '../PDB/Interpro_fam/csv/csv_ABCTransp_Prot_Kin.csv'
df_shuffled.to_csv(output_csv, index=False)

print(f"\n✅ CSV unico creato con successo in {output_csv}!")
