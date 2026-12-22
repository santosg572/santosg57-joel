file="dir.txt"

fil = open(file, 'r')

datos = fil.readlines()

def GenNombre(k=0):
  if k < 10:
    suje = suj+'0'+str(k)
    pat = pref+suje+':'
  else:
    suje = suj+str(k)
    pat = pref+suje+':'
  return (pat, suje)

def BuscarPatron(xx=0, datos=0):
  nl = len(datos)
  pat = xx[0]
  suj1 = xx[1]+'_task-rest_run' #rec-defaced'
  suj2 = xx[1]+'_rec-defaced'
#  print(pat)
#  print(suj)
  i=0
  while i < nl:
    ss = datos[i]
    ss = ss.replace('\n','')
    if pat in ss:
#      print(ss)
      j = i+1
      lista = []
      while j < nl:
        ss = datos[j]
        ss = ss.replace('\n','')
        if suj1 in ss or suj2 in ss:
#          print(ss)
          lista.append(ss)
        j = j+1
      break
    i = i+1
  return lista

i = 0
nl = len(datos) 
suj = 'sub-0'
pref = 'temporal/'
k = 1
while k < 62:
  xx = GenNombre(k)
  lista = BuscarPatron(xx, datos)
  if len(lista) != 8:
    print(xx[0])
  k = k+1
