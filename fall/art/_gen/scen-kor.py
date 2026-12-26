"""python scen-kor.py <namn>... [--snabb] [--spp=N] [--efter]  (--efter: bara efterarbete av senaste renderingen)"""
import sys, os, importlib.util
H = os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode = True
def las(fil, namn):
    s = importlib.util.spec_from_file_location(namn, os.path.join(H, fil)); m = importlib.util.module_from_spec(s); sys.modules[namn] = m; s.loader.exec_module(m); return m
las('scen-bas.py', 'bas'); las('scen-sal.py', 'sal'); las('scen-hyttan.py', 'hyttan'); las('scen-ute.py', 'ute')
for n in [a for a in sys.argv[1:] if not a.startswith('--')]: las(f'scen-{n}.py', 'scen_' + n.replace('-', '_')).kor()
