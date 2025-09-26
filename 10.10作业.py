import random
with open ("name_list.txt","r") as file:
    names = file.readlines()
    pick=random.choice(names)
    print(pick)
    