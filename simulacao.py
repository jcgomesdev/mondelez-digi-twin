import random, time
import numpy as np

def run_oven(temp, fault):
    temp += random.uniform(-2, 3)
    if fault == True:
        temp += 3
    elif temp >= 190:
        print("High temperature! cooling down...!")
        temp -= 5
    elif temp <= 170:
        print("Low temperature! heating up...!")
        temp += 5

    
    return(temp, fault)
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

state = {"flour" : 100, "sugar" : 64, "dough" : 0, "biscuit" : 0, "biscuit_pack" : 0, "temp" : 180, "fault" : False, "future" : None,
         "history" : [], "forecast" : []}


def step():
    if state["biscuit_pack"] >= 100:
        return state
    state["flour"], state["sugar"], state["dough"] = mixer_dough(state["flour"], state["sugar"], state["dough"])

    state["dough"], state["biscuit"] = baker_biscuit(state["dough"], state["biscuit"])

    state["biscuit"], state["biscuit_pack"] = pack_maker(state["biscuit"], state["biscuit_pack"])

    state["flour"], state["sugar"] = stock_check(state["flour"], state["sugar"])

    state["temp"], state["fault"] = run_oven(state["temp"], state["fault"])

    state["history"].append(round(state["temp"], 2))

    if len(state["history"]) > 30 :
        state["history"].pop(0)

    if len(state["history"]) >= 10:
        n = len(state["history"])
        x = np.arange(n)
        y = state["history"]
        coef = np.polyfit(x, y, 1)
        a = float(coef[0])
        b = float(coef[1])
        print(a, b)
        futuros = np.arange(n, n + 5)
        previsao = np.polyval(coef, futuros)
        state["forecast"] = [round(float(v), 2) for v in previsao]
        if a > 0:
            state["future"] = -(190 - state["temp"] / a)
        else: state["future"] = None

    else:
        state["forecast"] = []

    return state

if __name__ == "__main__":
    while state["biscuit_pack"] < 3:
        print(f"Oven: {state['temp']:.1f} °C | Flour: {state['flour']} kg | Sugar: {state['sugar']} kg | Dough: {state['dough']} und | Biscuit: {state['biscuit']} und | Packs: {state['biscuit_pack']} pack")
        time.sleep(1)



