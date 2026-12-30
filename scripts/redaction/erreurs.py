"""Formes inconnues d'un brouillon, module par module : python3 scripts/redaction/erreurs.py u81c"""
import sys,os,importlib
ici=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[ici,ici+'/unites']
m=importlib.import_module(sys.argv[1]); print('\n'.join(sorted(set(m.u.err))))
