import tomllib,os,sys
for n in sys.argv[1:]:
    e=tomllib.load(open(n+'/edit.toml','rb')); b={s['file'] for s in e.get('sound',[]) if not os.path.exists(n+'/'+s['file'])}; print(n,'missing:',b or 'none')
