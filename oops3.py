class parrot:
    species= "bird"
    def __init__(self,name,age):
        self.name=name
        self.age=age
parrot1=parrot("bluey",100)
parrot2=parrot("bingo",70)

print("bluey is a {}".format(parrot1.species))
print("bingois a {}".format(parrot2.species))


print("{}is{} years old".format(parrot1.name,parrot1.age))
print("{}is{} years old".format(parrot2.name,parrot2.age))
