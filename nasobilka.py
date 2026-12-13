import random
body = 0
for i in range(10):
    a = random.randint(1, 99)
    b = random.randint(1, 99)
    while True:
        vysledok = a * b
        odpoved = int(input(f"zadaj vysledok prikladu {a}*{b} = ? "))
        if odpoved == vysledok:
            body += 1
            break
        else:
            print("Nespravne, skus znova.")
print(body)