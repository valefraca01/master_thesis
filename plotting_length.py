import pandas as pd
import matplotlib.pyplot as plt
import numpy as np


# Funzione per caricare il CSV e calcolare la lunghezza delle sequenze
def load_and_calculate_lengths(csv_file):
    # Carica il file CSV
    df = pd.read_csv(csv_file)

    # Calcola la lunghezza della sequenza per ogni proteina
    df['length'] = df['Sequence'].apply(len)

    return df


def plot_length_distribution(clan_data, clan_labels,color_dict):
    plt.figure(figsize=(10, 6))

    # Crea un grafico per ciascun clan
    for data, label in zip(clan_data, clan_labels):
        color = color_dict.get(label, 'gray')  # Usa 'gray' come colore di default se il clan non è nel dizionario
        plt.hist(data['length'], bins=20, alpha=0.3, label=label,color=color)

    # Imposta i limiti dell'asse X fino a 4000
    plt.xlim(0, 1000)
    plt.ylim(0,250)

    # **1. Linee tratteggiate rosse ogni 100 unità (comprese quelle ogni 500)**
    for x in np.arange(100, 1001, 100):
        plt.axvline(x, color='red', linestyle='--', linewidth=0.5)

        # **2. Etichette numeriche ogni 500 unità**
    plt.xticks(np.arange(0, 1001, 100))

    # Aggiungi titolo e etichette
    plt.title('Distribuzione delle lunghezze delle sequenze del clan Concanavalin')
    plt.xlabel('Lunghezza della sequenza')
    plt.ylabel('Frequenza')
    plt.legend()

    #plt.savefig(fr"..\immagini\distribuzione_lunghezzeCampionate_Concan.png", dpi=300, bbox_inches='tight')

    # Mostra il grafico
    plt.show()


# File CSV dei tre clan
#AB_hidrolase= r"..\Pfam\Pfam_campionati_csv\AB_hydrolase_CL0028.csv"
#His_kin= r"..\Pfam\Pfam_campionati_csv\His_kinase_A_CL0025.csv"
concanavalina= r"..\Pfam\Pfam_campionati_csv\Concanavalin_CL0004.csv"
#clan_files = [AB_hidrolase, His_kin, concanavalina]
clan_files = [concanavalina]


# Lista per memorizzare i dati dei clan
clan_data = []

# Lista per memorizzare le etichette (label) di ciascun clan
clan_labels = []

# Mappa dei colori personalizzati per ogni clan (etichetta)
color_dict = {
    1: 'blue',    # Sostituisci 'Clan_A' con il nome reale della tua colonna label
    2: 'red',     # Sostituisci 'Clan_B' con il nome reale della tua colonna label
    3: 'green',   # Aggiungi altri clan se necessario
    # Puoi aggiungere ulteriori clan e colori qui
}

# Carica i dati per ciascun clan e ottieni le etichette
for file in clan_files:
    df = load_and_calculate_lengths(file)
    clan_data.append(df)
    # Prendi il valore unico della colonna 'label' (assumiamo che sia lo stesso per tutte le righe del file)
    clan_labels.append(df['label'].iloc[0])  # Ottieni la prima etichetta (presumibilmente uguale per tutto il file)

# Traccia il grafico
plot_length_distribution(clan_data, clan_labels,color_dict)
