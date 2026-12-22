import re

file="dir.txt"

fil = open(file, 'r')

datos = fil.readlines()

nl = len(datos)
suj = 'sub-0'
pref = 'temporal/'
suje = suj+'0'+str(1)
pat = pref+suje+':'

i=0
while i < nl:
  ss = datos[i]
  ss = ss.replace('\n','')
  if pat in ss:
    print(ss)
    break
  i = i+1

print(i)

def Gensujeto(k = 0):
  suj = 'sub-0'
  pref = 'temporal/'
  if k < 10:
    suje = suj+'0'+str(k)
    pat = pref+suje+':'
  else:
    suje = suj+str(k)
    pat = pref+suje+':'
  return (pat, suje)


print(pat)
k=1
while i < nl:
  ss = datos[i]
  ss = ss.replace('\n','')
  gg = Gensujeto(k)
  if gg[0] in ss:
    print('+++++++++++++++++++++++++++++++++++++++ ' + ss)
    list=[]
    i = i+1
    while i < nl:
      ss = datos[i]
      ss = ss.replace('\n','')
      if 'rec-defaced' in ss or 'rest_run' in ss:
        list.append(ss)
      else:
        break
      i = i+1
  k = k+1
