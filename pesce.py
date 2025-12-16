import random as bomberone
from eccezioni import TemperaturaCriticaError, PHCriticoError
from base import Organismo

class Pesce(Organismo):
    def __init__(self, nome, eta_max):
        super().__init__(nome, eta_max)

    def _check_parametri_ambientali(self, acquario):
        temp = acquario.get_temperatura()
        ph = acquario.get_ph()
        
        if temp > 35: 
            raise TemperaturaCriticaError(f"ACQUA BOLLENTE ({temp:.1f}°C)") #.1f per un decimale
        if temp < 5: 
            raise TemperaturaCriticaError(f"ACQUA GHIACCIATA ({temp:.1f}°C)")
        if ph < 4: 
            raise PHCriticoError(f"ACIDITÀ LETALE (pH {ph:.1f})")
        if ph > 10: 
            raise PHCriticoError(f"BASICITÀ LETALE (pH {ph:.1f})")

        malus_energia = 1
        if ph < 6.0 or ph > 8.0 or temp > 26 or temp < 8: 
            malus_energia = 2 #se le condizioni ambientali sono sfavorevoli, perdo più energia
        return malus_energia

    def _calcola_probabilita_cibo(self, acquario):
        temp = acquario.get_temperatura()
        probabilita = 0.5 
        if temp < 18 or temp > 25: probabilita = 0.2  #se la temperatura è sfavorevole, diminuisce la probabilità di trovare cibo, il pesce fa più fatica
        return probabilita

    def _nuota_casuale(self):
        self._applica_movimento(bomberone.choice([-1, 0, 1]), bomberone.choice([-1, 0, 1])) #muovimento casuale in x e y

    def _nuota_verso(self, target_x, target_y): #mi avvicino a un punto (cibo)
        mx, my = 0, 0
        if self._x < target_x: 
            mx = 1
        elif self._x > target_x: 
            mx = -1
        if self._y < target_y: 
            my = 1
        elif self._y > target_y: 
            my = -1
        self._applica_movimento(mx, my)

    def _nuota_via_da(self, pericolo_x, pericolo_y):
        mx, my = 0, 0
        if self._x < pericolo_x: mx = -1 
        elif self._x > pericolo_y: mx = 1 
        if self._y < pericolo_x: my = -1 
        elif self._y > pericolo_y: my = 1 
        self._applica_movimento(mx, my)

    def _applica_movimento(self, muovix, muoviy):
        new_x = self._x + muovix
        new_y = self._y + muoviy

        # Rimbalzo se tocco i bordi
        if new_x < 0:
            self._x = 0 - muovix
            if self._x > 19: #faccio comunque un controllo per sicurezza
                self._x = 19
        elif new_x > 19:
            self._x = 19 - muovix
            if self._x < 0: 
                self._x = 0
        else:
            self._x = new_x

        if new_y < 0:
            self._y = 0 - muoviy
            if self._y > 19: 
                self._y = 19
        elif new_y > 19:
            self._y = 19 - muoviy
            if self._y < 0: 
                self._y = 0
        else:
            self._y = new_y
        
        self._energia -= 1