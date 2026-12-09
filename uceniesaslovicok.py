txt = open('/home/polonec/Documents/Ivt/ucenie_sa_slovicok.txt', encoding='cp1250')
anglicke = []
slovenske = []
lc = 0
spravne = 0
nespravne = 0
for line in txt:
    if len(line) != 0: lc += 1
    if lc%2:
        slovenske.append(line.strip())
    else:
        anglicke.append(line.strip())
jazyk = str(input('zadaj jazyk a/s: '))
if jazyk == 'a':
    for i in range(lc//2):
        while True:
            odpovoved = str(input(f'zadaj preklad slova {slovenske[i]}: '))
            if odpovoved == anglicke[i]:
                spravne += 1
                break
            else:
                nespravne += 1
else:
    for i in range (lc//2):
        while True:
            odpovoved = str(input(f'zadaj preklad slova {anglicke[i]}: '))
            if odpovoved == slovenske[i]:
                spravne += 1
                break
            else:
                nespravne += 1
print(spravne, nespravne)