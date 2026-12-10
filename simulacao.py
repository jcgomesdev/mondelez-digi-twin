import random, time

def run_oven(temp):
    temp += random.uniform(-2, 3)
    if temp >= 190:
        print("High temperature! cooling down...!")
        temp -= 5
    elif temp <= 170:
        print("Low temperature! heating up...!")
        temp += 5

    return(temp)
def mixer_dough(flour, sugar, dough):
    if flour >= 5 and sugar >= 8:
        flour -= 5
        sugar -= 8
        dough += 1
        print("Mixing dough...)")

    return(flour, sugar, dough)
def stock_check(flour, sugar):
    if flour <= 20:
        print("Low on flour!")
        if flour <= 5:
            print("Refueling flour...")
            flour += 20
    if sugar <= 16:
        print("Low on sugar!")
        if sugar <= 8:
            print("Refueling sugar...")
            sugar += 30

    return(flour, sugar)
def baker_biscuit(dough, biscuit):
    if dough >= 3:
        biscuit += 1
        dough -= 3
        print("Biscuit cooked!")
    return(dough, biscuit)
def pack_maker(biscuit, biscuit_pack):
    if biscuit >= 5:
        biscuit_pack += 1
        biscuit -= 5

    return(biscuit, biscuit_pack)

biscuit_pack = 0
biscuit = 0
dough = 0
flour = 100
sugar = 64
temp = 180

while flour >= 5 and sugar >= 8:
    flour, sugar, dough = mixer_dough(flour, sugar, dough)

    dough, biscuit = baker_biscuit(dough, biscuit)

    biscuit, biscuit_pack = pack_maker(biscuit, biscuit_pack)

    print(f"Oven: {temp:.1f} °C | Flour:  {flour} kg | Sugar: {sugar} kg | Dough: {dough} und | Biscuit : {biscuit} und | Packs : {biscuit_pack} pack")

    flour, sugar = stock_check(flour, sugar)
        
    temp = run_oven(temp)

    time.sleep(1)


