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

for ss in dd:
  print(ss)
  filo.write('<figure>\n')
  ss1 = '<img src="'+ ss + '" alt="Italian Trulli">\n'
  filo.write(ss1)
  filo.write('<figcaption>' + ss + '</figcaption>+\n')
  filo.write('</figure>\n')

filo.write(l2)
filo.close()


