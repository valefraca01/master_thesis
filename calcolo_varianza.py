import torch
import numpy as np
from sklearn.decomposition import PCA

# Percorso del file .pth contenente gli embedding originali
embeddings_Pfam_path = "../Pfam/Pfam_embed/test_pfam_embed/CLS_embed/CLS_embed_protBERT.pth"  # Modifica con il percorso del tuo file .pth

# Carica il dizionario dal file .pth degli embedding
embed_dic = torch.load(embeddings_Pfam_path, map_location="cpu")

# Estrai gli embedding e gli ID
embeddings = list(embed_dic.values())  # Lista di liste
ids = list(embed_dic.keys())  # Lista degli ID

# Converti le liste in tensori PyTorch
embeddings_tensor = torch.tensor(embeddings, dtype=torch.float32)

# Verifica la forma del tensore risultante
print(f"Forma del tensore degli embedding: {embeddings_tensor.shape}")

# Converti in array NumPy per la PCA
embeddings_np = embeddings_tensor.numpy()

# Esegui la PCA per ridurre la dimensionalità a 50 componenti
n_components = 50
pca = PCA(n_components=n_components)
pca.fit(embeddings_np)

# Calcola la varianza spiegata dalle componenti
explained_variance = pca.explained_variance_ratio_

# Calcola la varianza cumulativa spiegata
cumulative_variance = explained_variance.cumsum()

# Stampa la varianza spiegata per ogni componente
print(f"Varianza spiegata dalle componenti principali:")
for i, var in enumerate(explained_variance):
    print(f"Componente {i+1}: {var*100:.2f}%")

# Stampa la varianza cumulativa
print(f"\nVarianza cumulativa spiegata:")
print(f"Varianza cumulativa dopo le {n_components} componenti: {cumulative_variance[-1]*100:.2f}%")
