import os,bisect;os.chdir(os.getenv('MAKEFUN_INPUT_DIR','/input'));f=os.listdir()[0];d=map(int,open(f).read().split());n=next
o=open(os.getenv('MAKEFUN_OUTPUT_DIR','/output')+'/'+f[:-2]+'out','w')
for _ in[0]*n(d):
 t=[]
 for x in[n(d)for _ in[0]*n(d)]:j=bisect.bisect_left(t,x);t[j:j+1]=x,
 print(len(t),file=o)
