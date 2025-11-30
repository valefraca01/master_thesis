import pandas as pd


def split_csv(input_csv, output_csv_80, output_csv_10_1, output_csv_10_2):
    """
    Suddivide un file CSV in tre file:
    - Uno con l'80% dei record
    - Due con il 10% dei record ciascuno
    """
    # Legge il CSV di input
    df = pd.read_csv(input_csv)

    # Calcola la dimensione per ogni set
    total_rows = len(df) #restituisce il conteggio delle righe del dataframe
    percent_80 = int(total_rows * 0.80)
    percent_10 = int(total_rows * 0.10)

    # Suddivide i dati in tre DataFrame
    df_80 = df.sample(n=percent_80, random_state=42) #estrae casualmente l'80% delle righe dal file
    remaining_df = df.drop(df_80.index) #crea un df che NON contiene le righe prese nella creazione di "df_80"

    df_10_1 = remaining_df.sample(n=percent_10, random_state=42)
    df_10_2 = remaining_df.drop(df_10_1.index)

    # Scrive i DataFrame nei file CSV di output
    df_80.to_csv(output_csv_80, index=False)
    df_10_1.to_csv(output_csv_10_1, index=False)
    df_10_2.to_csv(output_csv_10_2, index=False)

    print(f"File CSV creati: {output_csv_80}, {output_csv_10_1}, {output_csv_10_2}")


# path relativi dei singoli file
input_csv = r"..\Pfam\Pfam_uniti_fasta_csv\csv_unico.csv"
output_csv_80 = r"..\Pfam\Pfam_set\training.csv"
output_csv_10_1 = r"..\Pfam\Pfam_set\test.csv"
output_csv_10_2 = r"..\Pfam\Pfam_set\validation.csv"

split_csv(input_csv, output_csv_80, output_csv_10_1, output_csv_10_2)
