class Parrot:

   species = "bird"

   def __init__(self,name,age):
             self.name = name
             self.age = age

nah = Parrot("nah",10)
faa = Parrot("faa",7)

print("nah is a {}".format(nah.species))
print("faa is a {}".format(faa.species))

print("{} is {} years old".format(nah.name,nah.age))
print("{} is {} years old".format(faa.name,faa.age))
