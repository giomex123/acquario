# gestione_acquario.py
import random as bomberone
from eccezioni import PesceMortoError
from pesce import Pesce
from pianta import Pianta
from base import Cibo
from specie import PescePiccolo, PescePredatore, Gamberetto, PesceMorto
import time as luciocorsi

class Acquario:
    #valori iniziali
    def __init__(self):
        self._organismi = []
        self._livello_ossigeno = 200
        self._temperatura = 20.0
        self._ph = 7.0
        self._luce = "Media"
        self._giorno = 0 
        
        self.storia_pesci, self.storia_predatori, self.storia_gamberetti = [], [], []
        self.storia_piante, self.storia_carcasse = [], []
        self.storia_ossigeno, self.storia_temperatura, self.storia_ph, self.storia_ratio = [], [], [], []

#funzioni generali per simulazione
    def aggiungi_organismo(self, organismo):
        self._organismi.append(organismo)
    def aumenta_ossigeno(self, q):
        self._livello_ossigeno = min(250, self._livello_ossigeno + q)
    def diminuisci_ossigeno(self, q):
        self._livello_ossigeno = max(0, self._livello_ossigeno - q)
    def get_livello_ossigeno(self):
        return self._livello_ossigeno
    def get_temperatura(self):
        return self._temperatura
    def get_ph(self):
        return self._ph
    def get_luce(self):
        return self._luce
    def cambia_temperatura(self, d):
        self._temperatura += d
    def cambia_ph(self, d):
        self._ph = max(0, min(14, self._ph + d))
    def set_luce(self, l):
        self._luce = l
    
    def get_organismi(self): return self._organismi

#conteggio
    def visualizza_stato(self):
        stats = {"Piante":0, "Pesci":0, "Predatori":0, "Gamberetti":0, "Carcasse":0, "Cibo":0}
        for o in self._organismi:
            if o.is_vivo():
                if isinstance(o, Pianta): stats["Piante"]+=1
                elif isinstance(o, PescePiccolo): stats["Pesci"]+=1
                elif isinstance(o, PescePredatore): stats["Predatori"]+=1
                elif isinstance(o, Gamberetto): stats["Gamberetti"]+=1
                elif isinstance(o, PesceMorto): stats["Carcasse"]+=1
                elif isinstance(o, Cibo): stats["Cibo"]+=1

        print(f"\n╔═══════════════════════ STATO FINE GIORNO {self._giorno} ═══════════════════════╗")
        print(f"║ 🌡️ Temp: {self._temperatura:.1f}°C | 💧 pH: {self._ph:.1f} | 💨 O2: {self._livello_ossigeno:.1f} | ☀️ Luce: {self._luce}        ║")
        print(f"║ 🐟 {stats['Pesci']} | 🦈 {stats['Predatori']} | 🦐 {stats['Gamberetti']} | 🌿 {stats['Piante']} | 💀 {stats['Carcasse']} | 🥟 {stats['Cibo']}                         ║")
        print("╚═══════════════════════════════════════════════════════════════════╝")                     

#visualizzazione sulla griglia 20x20
        griglia = [['. ' for _ in range(20)] for _ in range(20)]
        for o in self._organismi:
            if not o.is_vivo(): continue 
            s = '?'
            if isinstance(o, Pianta): s = '🌿'
            elif isinstance(o, PescePiccolo): s = '🐟'
            elif isinstance(o, PescePredatore): s = '🦈'
            elif isinstance(o, Gamberetto): s = '🦐'
            elif isinstance(o, PesceMorto): s = '💀'
            elif isinstance(o, Cibo): s = '🥟'
            griglia[o._y][o._x] = s

        print("+" + "-"*40 + "+")
        for riga in griglia: print("| " + " ".join(riga) + " |")
        print("+" + "-"*40 + "+")
        luciocorsi.sleep(1)

#simulazione del giorno
    def simula_giorno(self):
        self._giorno += 1
        print(f"\n--- INIZIO SIMULAZIONE GIORNO {self._giorno} ---")
        
        # Dizionario per accumulare le morti: { "Causa Morte": ["Nemo_1", "Nemo_2"] }
        report_morti = {}

        for o in self._organismi[:]:
            
            if not o.is_vivo():
                if o in self._organismi: 
                    self._organismi.remove(o)
                continue

            try:
                o.esegui_azione(self)
            except PesceMortoError as e:
                # GESTIONE MORTE RAGGRUPPATA
                causa = str(e)
                if causa not in report_morti:
                    report_morti[causa] = []
                
                # Aggiungiamo il nome alla lista di questa causa
                report_morti[causa].append(o.get_nome())

                if o in self._organismi:
                    self._organismi.remove(o) 
                    if isinstance(o, Pesce) and not isinstance(o, PesceMorto):
                        carcassa = PesceMorto(f"Resti di {o.get_nome()}", o._x, o._y)
                        self._organismi.append(carcassa)
                        # NON stampiamo più qui la bara singola

        # STAMPA REPORT RIASSUNTIVO MORTI
        if report_morti:
            print("\n⚠️  BOLLETTINO DEI DECEDUTI:")
            for causa, nomi in report_morti.items():
                nomi_str = ", ".join(nomi)
                print(f"⚰️  [{nomi_str}] sono morti per: {causa}")

        self._livello_ossigeno = max(0, self._livello_ossigeno - 5)
        self.cambia_temperatura(bomberone.uniform(-0.5, 0.5))
        if bomberone.random() < 0.3: self.cambia_ph(bomberone.choice([-0.1, 0.1]))

        self.registra_dati()
        print("--- FINE SIMULAZIONE (Calcolo completato) ---")

#registrazioni deti per i grafici
    def registra_dati(self):
        c = {"pesci": 0, "pred": 0, "gamb": 0, "piante": 0, "carcasse": 0}
        for o in self._organismi:
            if not o.is_vivo(): continue
            if isinstance(o, PescePiccolo): c["pesci"]+=1
            elif isinstance(o, PescePredatore): c["pred"]+=1
            elif isinstance(o, Gamberetto): c["gamb"]+=1
            elif isinstance(o, Pianta): c["piante"]+=1
            elif isinstance(o, PesceMorto): c["carcasse"]+=1
            
        self.storia_pesci.append(c["pesci"])
        self.storia_predatori.append(c["pred"])
        self.storia_gamberetti.append(c["gamb"])
        self.storia_piante.append(c["piante"])
        self.storia_carcasse.append(c["carcasse"])
        self.storia_ossigeno.append(self._livello_ossigeno)
        self.storia_temperatura.append(self._temperatura)
        self.storia_ph.append(self._ph)
        ratio = c["pesci"] / c["pred"] if c["pred"] > 0 else 0
        self.storia_ratio.append(ratio)