import torch
from itertools import combinations
from sklearn.metrics.pairwise import cosine_similarity


def generate_combinations(ids):
    # Genera tutte le combinazioni con il primo ID rispetto agli altri
    return [(ids[0], mutation_id) for mutation_id in ids[1:]]


def compute_cosine_similarity_sklearn(tensor1, tensor2):
    # Sposta su CPU, stacca dal grafo computazionale e converte in numpy
    tensor1_np = tensor1.detach().cpu().numpy().reshape(1, -1)
    tensor2_np = tensor2.detach().cpu().numpy().reshape(1, -1)

    # Converte i tensori in array 2D per sklearn
    tensor1_np = tensor1.reshape(1, -1).numpy()
    tensor2_np = tensor2.reshape(1, -1).numpy()

    # Calcola la cosine similarity usando sklearn
    cosine_sim = cosine_similarity(tensor1_np, tensor2_np)[0][0]
    return cosine_sim


def manhattan_distance(tensor1, tensor2):
    return torch.sum(torch.abs(tensor1 - tensor2)).item()


def euclidean_distance(tensor1, tensor2):
    return torch.sqrt(torch.sum((tensor1 - tensor2) ** 2)).item()


# Path al file con gli embeddings
embeddings_path = "../proteine_artefatte/sostituzione_proteina_vera/embeddings/kinase_embed_diff_function.pth"
embed_dic = torch.load(embeddings_path, map_location="cpu", weights_only=True)

# Estrai gli ID e genera le coppie
identifiers = list(embed_dic.keys())
pairs = generate_combinations(identifiers)

print("id1,id2,cosine similarity,l1 distance,l2 distance")
for id1, id2 in pairs:
    embedding1 = torch.tensor(embed_dic[id1])
    embedding2 = torch.tensor(embed_dic[id2])

    cos_sim = compute_cosine_similarity_sklearn(embedding1, embedding2)
    l1_dist = manhattan_distance(embedding1, embedding2)
    l2_dist = euclidean_distance(embedding1, embedding2)

    print(f"{id1},{id2},{cos_sim},{l1_dist},{l2_dist}")
