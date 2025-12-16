#main.py
from gestione_acquario import Acquario
from pianta import Pianta
from specie import PescePiccolo, PescePredatore, Gamberetto
from base import Cibo
from pesce import Pesce
from grafici import mostra_grafico_avanzato


print("🐠 BENVENUTO NEL SIMULATORE ACQUARIO MODULARE 🐠")

acquario = Acquario()

# Inizializzazione
for i in range(15): acquario.aggiungi_organismo(Pianta(f"Pianta_{i}"))
for i in range(25): acquario.aggiungi_organismo(PescePiccolo(f"Nemo_{i}"))
for i in range(3): acquario.aggiungi_organismo(PescePredatore(f"Shark_{i}"))
for i in range(5): acquario.aggiungi_organismo(Gamberetto(f"Gamb_{i}"))

print("\n--- STATO INIZIALE (Giorno 0) ---")
acquario.visualizza_stato()

incorso = True
menu = True

while incorso:
    if menu:
        print(f"\n--- PREPARAZIONE GIORNO {acquario._giorno + 1} ---")
        print("[INVIO] Avvia Giorno | [0] Auto | [1] 🥟 Cibo | [2] 💧 Cambio Acqua (Reset O2/pH)")  #istruzioni per output
        print("[3] 🌡️ Riscaldatore | [4] ❄️ Refrigeratore | [5] ☀️ Luce | [q] Esci")
        
        scelta = input("Comando: ").strip()
        
        if scelta == "q": incorso = False; break
        elif scelta == "0": menu = False #avanzamento automatico della simulazione
        elif scelta == "1":
            q = int(input("Quanti? "))
            for _ in range(q): acquario.aggiungi_organismo(Cibo("Mangime"))
            print(f"Hai aggiunto {q} 🥟")
        elif scelta == "2":
            acquario._livello_ossigeno = 200  #valori iniziali dell'acquario
            acquario._ph=7.0
            print("Acqua cambiata.")
        elif scelta == "3": acquario.cambia_temperatura(2); print("Riscaldatore ON.")
        elif scelta == "4": acquario.cambia_temperatura(-2); print("Refrigeratore ON.")
        elif scelta == "5": acquario.set_luce(input("Luce (Bassa/Media/Alta): ").capitalize())

    if menu and scelta in ["1", "2", "3", "4", "5"]:
        continue 
        
    if incorso:
        acquario.simula_giorno()
        acquario.visualizza_stato()
        
        vivi = sum(1 for o in acquario.get_organismi() if isinstance(o, Pesce) and o.is_vivo())
        if vivi == 0:
            print("☠️ GAME OVER: Estinzione totale.") #se non ci sono più pesci vivi la simulazione si ferma
            break

mostra_grafico_avanzato(acquario)

#we bomberone, i migliori artisti del 2025 sono Tonypitony, Il Brasiliano, e il mitico luciocorsi!
#grazie per avere usato il nostro simulatore, se vuoi supportarci apri questo link (ti prego fallo): https://bit.ly/bomberoneluciocorsi 