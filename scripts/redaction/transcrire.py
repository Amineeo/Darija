"""Transcrit des enregistrements déjà extraits, pour comparer au texte de DODa : transcrire.py <rang> …
Demande torch, transformers et ffmpeg, absents par défaut."""
import subprocess,sys,numpy as np,torch
from transformers import WhisperForConditionalGeneration as M, WhisperProcessor as P
from lex import RACINE
W=sorted(map(int,sys.argv[1:])); torch.set_num_threads(2); n='ychafiqui/whisper-small-darija'
def son(w): return np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f'{RACINE}sources/redaction/wav/{w}.wav','-ar','16000','-ac','1','-f','f32le','pipe:1'],stdout=subprocess.PIPE,check=True).stdout,dtype=np.float32)
pr=P.from_pretrained(n); mo=M.from_pretrained(n,dtype=torch.float32).eval()
for i in range(0,len(W),8):
    b=W[i:i+8]; s=[son(w) for w in b]
    f=pr(s,sampling_rate=16000,return_tensors='pt').input_features
    with torch.inference_mode(): g=mo.generate(f,max_new_tokens=50,num_beams=1,language='ar',task='transcribe')
    for w,o in zip(b,pr.batch_decode(g,skip_special_tokens=True)): print(w,o,flush=True)
