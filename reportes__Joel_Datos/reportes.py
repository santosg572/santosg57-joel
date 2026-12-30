import subprocess

#dir = ls ../Joel_Datos/'

res = subprocess.run(["ls -1", '../../Joel_Datos'], capture_output=True)

print(res)


