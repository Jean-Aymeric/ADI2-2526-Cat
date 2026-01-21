from AlleyCat import AlleyCat
from PersianCat import PersianCat
from SiameseCat import SiameseCat

toto = SiameseCat("Sleeping", "Garfield")
toto.display()
titi = PersianCat("Awake", "Loulou")
tata = AlleyCat("Awake", "Mégatron")
titi.display()
tata.display()
for i in range(9):
    toto.die()
toto.display()
