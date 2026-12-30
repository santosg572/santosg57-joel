import subprocess
from pathlib import Path

p = subprocess.run('ls -1 ../../Joel_Datos | grep sub', shell=True, check=True, capture_output=True, encoding='utf-8')

# 'p' is instance of 'CompletedProcess(args='ls -la', returncode=0)'
#print(f'Command {p.args} exited with {p.returncode} code, output: \n{p.stdout}')

print(type(p))
print(dir(p))
print(type(p.stdout))

dd = p.stdout.split('\n')

dd = dd[:len(dd)-1]

print(dd)

res = []
suj = []
k = 1

for ss in dd:
#  print(ss)
  fil = '../../Joel_Datos/'+ss+'/func'
  existe = Path(fil)
  if existe.exists() == True:
    p = subprocess.run('ls -1 ../../Joel_Datos/'+ss+'/func/*rest_run*.gz', shell=True, check=True, capture_output=True, encoding='utf-8')
    dd1 = p.stdout.split('\n')
    print(ss + ' -- ' + str(len(dd1)-1))
    res.append(len(dd1)-1)
    suj.append((k, len(dd1)-1))
  else:
    print('----------------------------------------------- no existe el folder: ' + ss)
  k = k+1

print(res)
print(suj)


