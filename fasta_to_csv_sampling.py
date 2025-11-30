import pandas as pd
import os

file_fasta1=r"..\Pfam\proteine_Pfam\AB_hydrolase_CL0028.fasta"
file_fasta2=r"..\Pfam\proteine_Pfam\His_kinase_A_CL0025.fasta"
file_fasta3=r"..\Pfam\proteine_Pfam\Concanavalin_CL0004.fasta"

def fasta_to_csv(fasta_file, csv_file):
    """Converte un file FASTA in un file CSV, estraendo solo l'ID e la sequenza."""
    # il label sarà correlato con il clan_id presente nel nome del file .fasta
    if "CL0028" in fasta_file:
        label=1
    elif "CL0025" in fasta_file:
        label=2
    else:# quindi la concanavalina
        label=3
    records = []
    with open(fasta_file, 'r') as file:
        id_line = None
        sequence = []

        for line in file:
            line = line.strip()  # strip() rimuove possibili \n o \t all'inizio e alla fine della stringa...la pulisce
            if line.startswith('>'):
                # Se abbiamo un ID precedente, salviamo l'ID e la sequenza accumulata
                if id_line is not None:
                    sequence_tot = ''.join(sequence)
                    records.append({"ID": id_line, "label": label, "Sequence": sequence_tot})
                # Inizia un nuovo record con un nuovo ID
                id_line = line[1:].split('|')[0]  # Prende tutto dopo '>' e fino a '|'. Praticamente strip, restituisce una lista dove per ogni "|", c'è una virgola
                # name= line[1:].split('|')[2]   nel caso dovesse servire
                sequence = []  # Reset della sequenza
            else:
                # Accumula le linee della sequenza
                sequence.append(line)

        # Salva l'ultimo record, in quando non è più presente una riga contenente ">"!
        if id_line is not None:
            records.append({"ID": id_line, "label": label, "Sequence": sequence_tot})

    # Crea un DataFrame con le colonne ID,label e sequenza
    df = pd.DataFrame(records, columns=["ID","label","Sequence"])
    df.to_csv(csv_file, index=False)
    print(f"Convertito {fasta_file} in {csv_file}")


def make_sequences_same_length(csv_files, output_dir, target_length, min_length, max_length):
    """Filtra le sequenze in base alla lunghezza e campiona esattamente target_length sequenze.
       Se il numero di sequenze filtrate è minore di target_length, genera un errore.
    """
    os.makedirs(output_dir, exist_ok=True)

    for csv_file in csv_files:
        df = pd.read_csv(csv_file)

        # Filtra le sequenze in base alla lunghezza
        df["Seq_Length"] = df["Sequence"].apply(len)
        df_filtered = df[(df["Seq_Length"] >= min_length) & (df["Seq_Length"] <= max_length)]

        if len(df_filtered) < target_length:
            raise ValueError(f"❌ ERRORE: Il file {csv_file} ha solo {len(df_filtered)} sequenze valide "
                             f"(min: {min_length}, max: {max_length}), ma il target richiesto è {target_length}.")

        # Campiona casualmente target_length sequenze
        df_sampled = df_filtered.sample(n=target_length, replace=False, random_state=42)

        # Salva il file CSV modificato
        base_name = os.path.basename(csv_file)
        output_path = os.path.join(output_dir, base_name)
        df_sampled.drop(columns=["Seq_Length"], inplace=True)  # Rimuove la colonna temporanea
        df_sampled.to_csv(output_path, index=False)

        print(f"Salvato il file normalizzato in {output_path}")


if __name__ == "__main__":#evita che questa riga di codice venga eseguita se lo script è importato
    # Elenco dei file FASTA da convertire
    fasta_files = [file_fasta1,file_fasta2,file_fasta3]
    csv_files = []

    # Converte ogni file FASTA in CSV
    for fasta_file in fasta_files:
        csv_file = fasta_file.replace(".fasta", ".csv")
        fasta_to_csv(fasta_file, csv_file)
        csv_files.append(csv_file)

    # Lunghezza target (numero di sequenze uniformi per file)
    target_length = 1000  # Modifica secondo necessità

    # Directory di output per i file CSV uniformati
    output_dir = r"..\Pfam\Pfam_campionati_csv"

    # Uniforma la lunghezza delle sequenze nei file CSV
    make_sequences_same_length(csv_files, output_dir, target_length,200,700)
