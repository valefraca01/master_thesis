import torch

# Percorso del file .pth contenente gli embedding post-PCA
embeddings_Pfam_path = "../Pfam/Pfam_embed/Pfam_test_avg_embed.pth"  # Modifica con il percorso del tuo file .pth post-PCA

# Carica il dizionario dal file .pth degli embedding ridotti
embed_dic = torch.load(embeddings_Pfam_path, map_location="cpu")

# Estrai gli embedding
embeddings = list(embed_dic.values())  # Lista di tensori

# Stampa la forma di ciascun embedding e verifica se hanno la stessa dimensione
print("Verifica delle dimensioni degli embedding post-PCA:")
embedding_shape = None  # Variabile per memorizzare la dimensione di un embedding

# Verifica se tutti gli embedding hanno la stessa dimensione
for i, embedding in enumerate(embeddings):
    # Controlla il tipo di embedding
    if isinstance(embedding, list):
        print(f"Embedding {i} è una lista. Lo convertirò in un tensore.")
        embedding = torch.tensor(embedding)  # Converti la lista in tensore PyTorch

    print(f"Shape of embedding {i}: {embedding.shape}")

    # Se non è ancora stato settato il shape di riferimento, settalo
    if embedding_shape is None:
        embedding_shape = embedding.shape
    elif embedding.shape != embedding_shape:
        print(f"Discrepanza rilevata: l'embedding {i} ha una dimensione diversa!")
        break
else:
    print("Tutti gli embedding hanno la stessa dimensione.")
