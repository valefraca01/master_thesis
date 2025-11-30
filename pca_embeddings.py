import torch
import numpy as np
from sklearn.decomposition import PCA

# Imposta un seed per garantire risultati riproducibili
np.random.seed(42)  # Imposta il seed di NumPy
torch.manual_seed(42)  # Imposta il seed di PyTorch

# Path del file .pth contenente gli embeddings
embeddings_path = "../Pfam/Pfam_embed/test_pfam_embed/CLS_embed/CLS_embed_protBERT.pth"  # Sostituisci con il percorso del tuo file .pth
output_path = "../Pfam/Pfam_embed/test_pfam_embed/CLS_embed/CLS_PCA_embed_protBERT.pth"  # Sostituisci con il percorso di output

# Carica gli embeddings dal file .pth
embed_dic = torch.load(embeddings_path, map_location="cpu")  # Carica il dizionario di embeddings

# Ottieni la lista degli embedding (valori) e le relative ID (chiavi)
embeddings = list(embed_dic.values())  # Lista di oggetti (probabilmente liste)
ids = list(embed_dic.keys())  # ID delle proteine

# Verifica il tipo di ogni embedding e convertilo in tensori PyTorch se necessario
embeddings_tensor = []
for embedding in embeddings:
    if isinstance(embedding, list):  # Se è una lista, convertila in un tensore
        embeddings_tensor.append(torch.tensor(embedding, dtype=torch.float32))  # Converte in tensore PyTorch
    else:
        embeddings_tensor.append(embedding)  # Se è già un tensore, mantienilo così

# Ora che tutti gli embedding sono tensori, possiamo applicare la PCA
embeddings_tensor = torch.stack(embeddings_tensor)  # Combina tutti gli embedding in un singolo tensore
embeddings_np = embeddings_tensor.numpy()  # Convertilo in un array NumPy per la PCA

# Applica la PCA per ridurre la dimensionalità (ad esempio, a 50 dimensioni)
n_components = 50  # Scegli il numero di componenti principali che vuoi mantenere
pca = PCA(n_components=n_components)
reduced_embeddings = pca.fit_transform(embeddings_np)  # Riduci la dimensionalità degli embedding

# Crea un nuovo dizionario con gli ID e gli embeddings ridotti
reduced_embed_dic = {ids[i]: torch.tensor(reduced_embeddings[i]) for i in range(len(ids))}

# Salva il dizionario con gli embeddings ridotti in un file .pth
torch.save(reduced_embed_dic, output_path)

print(f"Embeddings ridotti salvati in {output_path}")
