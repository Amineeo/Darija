"""Extrait les enregistrements en WAV pour transcrire.py : python3 scripts/redaction/sons.py 3166 3636"""
import glob,sys,os
import pyarrow.parquet as pq
from lex import RACINE as R
cache=R+'sources/redaction/wav/'; os.makedirs(cache,exist_ok=True)
W=sorted(w for w in map(int,sys.argv[1:]) if not os.path.exists(f'{cache}{w}.wav')); r=0
for f in sorted(glob.glob(R+'sources/doda-audio/*.parquet')):
    pf=pq.ParquetFile(f); n=pf.metadata.num_rows; V=[w for w in W if r<=w<r+n]; q=r
    if V:
        for lot in pf.iter_batches(columns=['audio'],batch_size=100):
            for w in V:
                if q<=w<q+lot.num_rows: open(f'{cache}{w}.wav','wb').write(lot.column(0)[w-q].as_py()['bytes'])
            q+=lot.num_rows
            if q>V[-1]: break
    r+=n
