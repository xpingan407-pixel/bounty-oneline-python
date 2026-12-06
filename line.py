print(''.join(chr(9601+int(7*(v-min(n))/((max(n)-min(n)) or 1))) for n in [list(map(float,__import__('sys').stdin.read().split()))] for v in n))
