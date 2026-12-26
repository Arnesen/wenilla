# words.py video...: the words of every line by number, with the second each is heard
import tomllib,sys
for n in sys.argv[1:]:
    for l in tomllib.load(open(f'{n}/script.toml','rb'))['line']:
        try: d=tomllib.load(open(f"{n}/voice/{l['id']}.toml",'rb'))
        except FileNotFoundError: print(l['id'],'not spoken yet'); continue
        print(l['id'],d['seconds'],' '.join(f'{k}:{w[0]}@{w[1]:.1f}' for k,w in enumerate(d['words'])))
