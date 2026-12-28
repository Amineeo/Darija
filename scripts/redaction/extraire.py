"""Extrait de DODa-audio les sons des unités données : extraire.py <dossier> b1-37 b1-38 (un cache évite de relire les gros fichiers)."""
import glob,json,os,shutil,sys
import pyarrow.parquet as pq
from lex import RACINE
sortie,*U=sys.argv[1:]; cache=RACINE+'sources/redaction/wav/'; os.makedirs(cache,exist_ok=True); os.makedirs(sortie,exist_ok=True)
L={k:v for k,v in json.load(open(RACINE+'scripts/audio/doda.json')).items() if k[:5] in U}
W=sorted({v for v in L.values() if not os.path.exists(f'{cache}{v}.wav')}); r=0
for f in sorted(glob.glob(RACINE+'sources/doda-audio/*.parquet')):
    pf=pq.ParquetFile(f); n=pf.metadata.num_rows; V=[w for w in W if r<=w<r+n]; q=r
    if V:
        for lot in pf.iter_batches(columns=['audio'],batch_size=100):
            for w in V:
                if q<=w<q+lot.num_rows: open(f'{cache}{w}.wav','wb').write(lot.column(0)[w-q].as_py()['bytes'])
            q+=lot.num_rows
            if q>V[-1]: break
    r+=n
for k,v in L.items(): shutil.copy(f'{cache}{v}.wav',f'{sortie}/{k}.wav')
