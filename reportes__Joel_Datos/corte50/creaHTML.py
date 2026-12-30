import subprocess

l1 = '''
<!DOCTYPE html>
<html>
<head>
<title>Page Title</title>
</head>
<body>
'''

t1='<h1>This is a Heading</h1>'

t2 = '<p>This is a paragraph.</p>'

l2 = '''
</body>
</html>
'''

filo = open('images_anat.html', 'w')

p = subprocess.run('ls -1 *.png', shell=True, check=True, capture_output=True, encoding='utf-8')

dd = p.stdout.split('\n')

filo.write(l1)

cc = ['No existe folder "anat" del sujeto 24',
'No existe el archivo "rec-defaced" del sujeto 44',
'Número de sesiones para cada sujeto respectivamente:',
'[3, 3, 3, 3, 3, 3, 2, 3, 3, 3, 3, 2, 2, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 2, 3, 3, 3, 3, 2, 3, 3, 3, 2, 3, 3, 3, 3, 2, 3, 3, 3]',
'Se muestra (sujeto, num. sesiones) respectivamente: ',
'[(1, 3), (2, 3), (3, 3), (4, 3), (5, 3), (6, 3), (7, 2), (8, 3), (9, 3), (10, 3), (11, 3), (12, 2), (13, 2), (14, 3), (15, 3), (16, 3), (17, 3), (18, 3), (19, 3), (20, 3), (21, 3), (22, 3), (23, 3), (24, 3), (25, 3), (26, 3), (27, 3), (28, 3), (29, 3), (30, 3), (31, 3), (32, 3), (33, 3), (34, 3), (35, 3), (36, 3), (37, 3), (38, 3), (39, 3), (40, 3), (41, 3), (42, 3), (43, 3), (44, 2), (45, 3), (46, 3), (47, 3), (48, 3), (49, 2), (50, 3), (51, 3), (52, 3), (53, 2), (54, 3), (55, 3), (56, 3), (57, 3), (58, 2), (59, 3), (60, 3), (61, 3)]',
'-------------------------------------------------']

tt = 'Reporte de los 61 sujetos junto con el corte 50 de la imagen anatómica'
 
filo.write('<h2>'+tt+'</h2>\n\n\n')

for ss in cc:
  filo.write('<p>' + ss + '</p>\n\n')


for ss in dd:
  print(ss)
  filo.write('<figure>\n')
  ss1 = '<img src="'+ ss + '" alt="Italian Trulli">\n'
  filo.write(ss1)
  filo.write('<figcaption>' + ss + '</figcaption>+\n')
  filo.write('</figure>\n')

filo.write(l2)
filo.close()


