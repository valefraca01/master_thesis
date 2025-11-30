import pandas as pd
import torch
from tqdm import tqdm
from transformers import BertTokenizer, BertModel
import json

# === Percorsi ===
'''
path_csv_con_deossiribo_mutations = "../proteine_artefatte/sostituzione_proteina_vera/deoxyribonuclease_mut_til_100_different_function.csv"
fake_proteins_embed_out = "../proteine_artefatte/sostituzione_proteina_vera/embeddings"
'''


all_pfam= "../Pfam/Pfam_set/test.csv" #questi due path sono scritti linux-friendly!!!
out_path= "../Pfam/Pfam_embed/test_pfam_embed/CLS_embed"

# === Carica tokenizer e modello ProtBERT ===
tokenizer = BertTokenizer.from_pretrained("Rostlab/prot_bert", do_lower_case=False)
model = BertModel.from_pretrained("Rostlab/prot_bert")
device = "cuda"
model = model.to(device)

# === Carica sequenze ===
df = pd.read_csv(all_pfam)
seqs = [str(i) for i in df["Sequence"].tolist()]
ids = [str(j) for j in df["ID"].tolist()]

# === Pre-processa le sequenze (spazi tra amminoacidi) CARATTERISTICA DI PROTBERT!!!!!!!!!!!===
seqs = [" ".join(list(seq)) for seq in seqs]  # 'ACDEF' -> 'A C D E F'

# === Tokenizza UNA sequenza alla volta ===
embeddings = []
for seq in tqdm(seqs):
    # Tokenizzazione della sequenza (senza troncamento)
    tokenized_seq = tokenizer(seq, return_tensors='pt', truncation=False, padding=False)

    # Sposta su device (GPU o CPU)
    tokenized_seq = {key: val.to(device) for key, val in tokenized_seq.items()}

    # Estrazione degli embeddings
    with torch.no_grad():
        output = model(**tokenized_seq)
        last_hidden_state = output.last_hidden_state  # shape: (1, seq_len, hidden_dim)

        # Media della last_hidden_state
        #embedding = last_hidden_state.squeeze(dim=0).mean(dim=0).cpu().tolist()  # Media lungo la sequenza
        embedding = last_hidden_state.squeeze(dim=0)[0].cpu().tolist()  # Prende l'output del token CLS
        embeddings.append(embedding)

# === Salva gli embeddings in un dizionario ===
embed_dic = dict(zip(ids, embeddings))
torch.save(embed_dic, f"{out_path}/CLS_embed_protBERT.pth")

# Opzionale: Salvataggio in formato JSON
#with open(f"{out_path}/deoxy_mutations_protBERT_embeddings.json", "w") as f:
#     json.dump(embed_dic, f, indent=2)
