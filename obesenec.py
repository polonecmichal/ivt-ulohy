import random
txt = open('/home/polonec/Documents/Ivt/obesenec.txt')
slova = []
for words in txt:
    slova.append(words.strip())
hadanka = random.choice(slova)
final = ('*'*len(hadanka))
print(final)
while '*' in final:
    pokus = input(str('hadaj slovo: '))
    for i in range(len(hadanka)):
        if hadanka[i] == pokus:
            final.replace(final[i], hadanka[i])
    print(final)