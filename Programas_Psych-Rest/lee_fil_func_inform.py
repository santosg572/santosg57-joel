import nibabel as nib
import numpy as np
import matplotlib.pyplot as plt
import sys

if len(sys.argv) < 2:
    print("Uso: python3 script.py <nombre>")
    sys.exit(1)

#file = "bids_psyres/sub-001/anat/sub-001_rec-defaced_T1w.nii.gz"

nl = len(sys.argv)

for i in range(1,nl):
  file = sys.argv[i]
#  print(file)

  img = nib.load(file)
  data = img.get_fdata()

#print(type(data))

  ss = data.shape
  x1 = np.min(data)
  x2 = np.max(data)

  dd = file.split('/')
  ln = len(dd)
  print(dd[ln-1],';', ss,';',x1,';',x2)


