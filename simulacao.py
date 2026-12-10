import random, time

flour = 100
sugar = 64
temp = 180

while flour >= 5 and sugar >= 8:
    flour -= 5
    sugar -= 8
    temp += random.uniform(-2, 3)

    print(f"Oven: {temp:.1f} °C | Flour:  {flour} kg | Sugar: {sugar} kg")

    if flour <= 20:
        print("Low on flour!")
        if flour <= 5:
            print("Refueling flour...")
            flour += 20
            time.sleep(1)
    if sugar <= 16:
        print("Low on sugar!")
        if sugar <= 8:
            print("Refueling sugar...")
            sugar += 30
            time.sleep(1)
        
    if temp >= 190:
        print("High temperature! coolind down...!")
        temp -= 5
        time.sleep(1)
    elif temp <= 170:
        print("Low temperature! heating up...!")
        temp += 5
        time.sleep(1)
    time.sleep(1)