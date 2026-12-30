import nibabel as nib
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

for ss in dd:
  print(ss)
  fil = '../../Joel_Datos/'+ss+'/func'
  existe = Path(fil)
  if existe.exists() == True:
    p = subprocess.run('ls -1 ../../Joel_Datos/'+ss+'/func/*rest_run*.gz', shell=True, check=True, capture_output=True, encoding='utf-8')
    dd1 = p.stdout.split('\n')
    dd1 = dd1[:len(dd1)-1]
    for ss1 in dd1:
      print(ss1)
      vol = nib.load(ss1)
      print(type(vol.shape))
      vol1 = vol.get_fdata()
      print(ss1 + ' --- ' + str(vol1.shape))
  else:
    print('----------------------------------------------- no existe el folder: ' + ss)



