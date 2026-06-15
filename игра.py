import random
from random import randint
class Warrior:
    hp = 100
    def defense(self):
        self.hp -= 20
    def atak(self,defender):
        defender.defense()

Anton = Warrior()
Saha = Warrior()
Anton_won = False
Saha_won = False
while(Anton_won == False and Saha_won == False):
    rand = randint(1,100)
    if rand > 50:
        print('Anton атакует Sahy')
        Anton.atak(Saha)
        print('У Saha осталось ', Saha.hp, 'здоровья')
    else:
        print('Saha атакует Antona')
        Saha.atak(Anton)
        print('У Anton осталось', Anton.hp, 'здоровья')
    if Anton.hp == 0:
        Saha_won = True
    if Saha.hp == 0:
        Anton_won = True
    print()
if Saha_won  == False:
    print('Saha выиграл, Antona в нокауте')
else:
    print('Anton выиграл, Saha в накауте')





