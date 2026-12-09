txt = open("/home/polonec/Downloads/spokojnost_1.txt", encoding='cp1250')
lc = 0
vyjadr = {}
den = 1
reakcie = 0
predhod = 0
for line in txt:
    if len(line) != 0:
        lc += 1
    line = line.split()
    hodiny = line[0][:2]
    vyjadr[hodiny] = vyjadr.setdefault(hodiny,0)+1
    if int(predhod) > int(hodiny):
        print(den, reakcie)
        den += 1
        reakcie = 0
    predhod = hodiny
    reakcie += 1
print(den,reakcie)