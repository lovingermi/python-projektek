import random

random_lista = [random.randint(1,10) for _ in range(10)]
#Szótárban eltárolva a páross számok,
#Darabszám elmentveha ugyanaz a páros szám többszőr előfordul,
#valamint rögzítve az redeti listában elhelyezkedés index szerint. 

parosszamok = {}

for index, szam in enumerate(random_lista):
  if szam %2 == 0:
    if szam not in parosszamok:
      parosszamok[szam]= {'darab': 1, 'index': [index]}
      parosszamok[szam]['index'] = [index]
    else:
      parosszamok[szam]['darab'] += 1
      parosszamok[szam]['index'].append(index)

#Kiíratás
print('Teljes lista:', end='\n\n')
print(*random_lista, sep=',')
print()
if parosszamok:
  print(f'A listában {len(parosszamok)} db. páros szám van')
  for parosszam, adat in parosszamok.items():
    indexek = ', '.join(str(index) for index in adat['index'])
    print(f'A(z) {parosszam} szám '
    f'{adat["darab"]} db. van a listában (indexek: {indexek})')
else:
  print('Nincs a listában párosszám')



