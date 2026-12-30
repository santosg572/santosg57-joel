import subprocess

p = subprocess.run('ls -1 ../../Joel_Datos | grep sub', shell=True, check=True, capture_output=True, encoding='utf-8')

# 'p' is instance of 'CompletedProcess(args='ls -la', returncode=0)'
#print(f'Command {p.args} exited with {p.returncode} code, output: \n{p.stdout}')

print(type(p))
print(dir(p))
print(type(p.stdout))

dd = p.stdout.split('\n')

print(dd)

sub = dd[0]

print(sub)

p = subprocess.run('ls -1 ../../Joel_Datos/'+sub+'/anat/*rec-defaced*.nii.*', shell=True, check=True, capture_output=True, encoding='utf-8')
dd = p.stdout.split('\n')

print(dd)

