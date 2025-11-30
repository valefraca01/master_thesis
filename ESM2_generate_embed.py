import pandas as pd
import torch
from tqdm import tqdm
from transformers import AutoTokenizer, AutoModel
import json


all_pfam_proteins= "../Pfam/Pfam_set/test.csv" #questi due path sono scritti linux-friendly!!!
out_path= "../Pfam/Pfam_embed/test_pfam_embed/CLS_embed"



'''
path_csv_mutations= "../proteine_artefatte/sostituzione_proteina_vera/deoxyribonuclease_mut_til_100_different_function.csv"
fake_proteins_embed_out= "../proteine_artefatte/sostituzione_proteina_vera/embeddings"
'''

# Carica il tokenizer e il modello ESM2
tokenizer = AutoTokenizer.from_pretrained("facebook/esm2_t30_150M_UR50D", trust_remote_code=True)
model = AutoModel.from_pretrained("facebook/esm2_t30_150M_UR50D", trust_remote_code=True, output_hidden_states=True)
device_type = 'cuda'
device = torch.device(device_type)
model.to(device)


#estraggo le sequenze ed i rispettivi ID utilizzando pandas
df = pd.read_csv(all_pfam_proteins)
seqs=[str(i) for i in df["Sequence"].tolist()] #controlla la colonna delle sequenze come è scritta nel csv!!!!!!!
ids=[str(j) for j in df["ID"].tolist()]


# Tokenizza le sequenze
tokenized_seqs= tokenizer(seqs, truncation=False) #con "truncation=False" non tronco nessuna sequenza/mi torna un dizionario!!!!
inputs = [torch.tensor(tokenized_seq).view(1, -1) for tokenized_seq in tokenized_seqs["input_ids"]] #lo chiamo "inputs" perchè sarà l'input effettivo del modello
embeddings = []

#progress_bar = tqdm(range(len(inputs)))
a=0
#qui i TENSORI veri e propri vengono dati al modello
for input_seq in inputs:
    input_seq = input_seq.to(device)
    with torch.no_grad():
        #average_embedding = model(input_seq).hidden_states[-1].squeeze(dim=0).mean(0)#QUI vengono dati al modello i tensori!!!
        first_token_embedding = model(input_seq).hidden_states[-1].squeeze(dim=0)[0] #prendo l'embedding del token CLS dell'ultimo layer
    embeddings.append(first_token_embedding.tolist())
    a=a+1
    print(a)
    #progress_bar.update(1)

embed_dic = dict(zip(ids, embeddings)) #crea un dizionario con id e rispettivo embedding

torch.save(embed_dic, f"{out_path}/CLS_embed_150M.pth")#salva il dizionaro in formato .pth in uno specifico path

#with open(f"{out_path}/all_pfam_proteins_650M.json", "w") as f:
#    json.dump(embed_dic, f, indent=2)


