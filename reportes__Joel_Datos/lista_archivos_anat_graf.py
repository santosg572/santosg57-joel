import subprocess
from pathlib import Path
import nibabel as nib
import matplotlib.pyplot as plt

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
  fil = '../../Joel_Datos/'+ss+'/anat'
  existe = Path(fil)
  if existe.exists() == True:
    p = subprocess.run('ls -1 ../../Joel_Datos/'+ss+'/anat', shell=True, check=True, capture_output=True, encoding='utf-8')
    dd1 = p.stdout.split('\n')
    ban = 0
    rec = ''
    for ss1 in dd1:
      if 'rec-defaced' in ss1:
        ban = 1
        rec = ss1
    if ban:
      print(rec)
      rec1 = rec[:len(rec)-3]+'.png'
      print(rec1)
      vol = nib.load('../../Joel_Datos/'+ss+'/anat/'+rec)
      print(type(vol.shape))
      vol = vol.get_fdata()
      print(vol.shape)
      img = vol[:,:,50]
      plt.imsave(rec1, img, cmap='gray')
    else:
      print('---------------------------------------------- no exite rec-defaced')
  else:
    print('----------------------------------------------- no existe el folder: ' + ss)



