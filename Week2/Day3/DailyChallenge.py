import random

list_of_numbers = [random.randint(0, 10000) for _ in range(20000)]

target_number   = 3728

seen = set()
pairs_found = set()

for number in list_of_numbers:
    complement = target_number - number
    if complement in seen:
        pairs_found.add((number, complement))
    
    seen.add(number)

print(f"Foram encontrados {len(pairs_found)} pares que somam {target_number}:")
for pair in pairs_found:
    print(pair)