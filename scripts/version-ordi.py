import sys
s=open(sys.argv[1]).read();d=open(sys.argv[2]).read().replace('<','\\u003c')
s=s.replace("if(!ok){const res=await fetch('recettes.json');BASE=await res.json();}","if(!ok){BASE="+d+";}")
assert 'BASE=[{' in s or 'BASE=[\n' in s
open(sys.argv[3],'w').write(s)
