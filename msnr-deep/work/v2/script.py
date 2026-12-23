"""Write <episode dir>/work/script.txt from v2/scripts.py. Usage: python3 script.py <n> en|th"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import scripts
n, lang = int(sys.argv[1]), sys.argv[2]
root = f"{os.path.dirname(os.path.dirname(os.path.dirname(HERE)))}/msnr-deep-ep{n}" + ("-th" if lang == "th" else "")
open(f"{root}/work/script.txt", "w").write(scripts.EP[n][lang].strip() + "\n")
