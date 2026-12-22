import nibabel as nib
import numpy as np
import matplotlib.pyplot as plt
import sys

if len(sys.argv) < 2:
    print("Uso: python3 script.py <nombre>")
    sys.exit(1)

#file = "bids_psyres/sub-001/anat/sub-001_rec-defaced_T1w.nii.gz"

file = sys.argv[1]

img = nib.load(file)
data = img.get_fdata()

#print(type(data))

ss = data.shape
x1 = np.min(data)
x2 = np.max(data)

print(file,';', ss,';',x1,';',x2)

img = data[:,:,50]

plt.imshow(img)
nombre=file

nombre = nombre.split('/')
nombre = nombre[3]
ll = len(nombre)
nombre = nombre[:ll-7]
print(nombre)

#plt.title(file, fontsize=12, pad=10)
plt.imsave(nombre+'.png', img)
#plt.show()

