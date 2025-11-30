import torch
from itertools import combinations
from tqdm import tqdm

#Controlla l'ho modificato per fare tutte le combinazioni rispetto a un id specifico !!!!!!!!!!!!!!!!
def generate_combinations(ids):
    return list(combinations(ids, 2))

    # Generate all possible combinations of the ids with length 2
    #return [(ids[0], mutation_id) for mutation_id in ids[1:]]


def compute_cosine_similarity(tensor1, tensor2):
    # Ensure both tensors are 1-dimensional and have the same shape
    assert tensor1.shape == tensor2.shape #è un messaggio opzionale di errore

    # Calculate the dot product between the two tensors
    dot_product = torch.dot(tensor1, tensor2)

    # Calculate the L2 norms of the tensors
    norm_tensor1 = torch.norm(tensor1)
    norm_tensor2 = torch.norm(tensor2)

    # Calculate the cosine similarity
    cosine_sim = dot_product / (norm_tensor1 * norm_tensor2)

    return cosine_sim.item()  # Return as a regular Python number


def manhattan_distance(tensor1, tensor2):
    """
    Computes the Manhattan (L1) distance between two 1D PyTorch tensors.

    Args:
        tensor1: First 1D PyTorch tensor
        tensor2: Second 1D PyTorch tensor of the same size as tensor1

    Returns:
        The Manhattan distance as a scalar tensor
    """
    return torch.sum(torch.abs(tensor1 - tensor2))


def euclidean_distance(tensor1, tensor2):
    """
    Computes the Euclidean (L2) distance between two 1D PyTorch tensors.

    Args:
        tensor1: First 1D PyTorch tensor
        tensor2: Second 1D PyTorch tensor of the same size as tensor1

    Returns:
        The Euclidean distance as a scalar tensor
    """
    return torch.sqrt(torch.sum((tensor1 - tensor2) ** 2))


embeddings_path = "../Pfam/Pfam_embed/test_pfam_embed/CLS_embed/CLS_PCA_embed_protBERT.pth"
embed_dic = torch.load(embeddings_path, map_location="cpu", weights_only=True)#se il dizionario è lo stesso non  mi torna il path
identifiers = list(embed_dic.keys())
pairs = generate_combinations(identifiers)
#progress_bar = tqdm(range(len(pairs)))

print("id1,id2,cosine similarity,l1 distance,l2 distance")
for id1, id2 in pairs:
    #embedding1 = torch.tensor(embed_dic[id1])#ho usato torch.tensor perchè list non può avere shape!!!!!!
    #embedding2 = torch.tensor(embed_dic[id2])
    embedding1 = embed_dic[id1].clone().detach()#queste due sono per gli embedding generati a seguito di PCA, che sono tensori e non liste
    embedding2 = embed_dic[id2].clone().detach()
    cosine_similarity = compute_cosine_similarity(embedding1, embedding2)
    l1_distance = manhattan_distance(embedding1, embedding2)
    l2_distance = euclidean_distance(embedding1, embedding2)
    print(f"{id1},{id2},{cosine_similarity},{l1_distance},{l2_distance}")
    #progress_bar.update(1)
