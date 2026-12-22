import subprocess

#res = subprocess.run(["ls", "-la", "/tmp"], capture_output=True, text=True, check=True)

cmd = "set -o pipefail; ls -1 | grep .png"
res = subprocess.run(
    cmd,
    shell=True,
    executable="/bin/bash",
    capture_output=True,
    text=True,
    check=True,
)

files =res.stdout
files = files.split('\n')
print(type(files))
print(files)

fileo = 'images_anat.html'
filo = open(fileo, 'w')

f1='''
<!DOCTYPE html>
<html>
<head>
<title>Page Title</title>
</head>
<body>
'''

#<h1>This is a Heading</h1>
#<p>This is a paragraph.</p>

f2 = '''
</body>
</html>
'''

filo.write(f1)

for ss in files:
  mm = '<img src='+ss+' alt='+ss+' />\n'
  print(mm)
  filo.write(mm)
  tt = '<p>'+ss+'</p>\n'
  filo.write(tt)
filo.write(f2)
filo.close()

