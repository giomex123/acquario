import random as bomberone
import math #x calcoli distanza
from eccezioni import PesceMortoError, LivelloOssigenoBassoError, TemperaturaCriticaError, PHCriticoError
from base import Organismo, Cibo
from pesce import Pesce
from pianta import Pianta

class PesceMorto(Organismo):
    def __init__(self, nome, x, y):
        super().__init__(nome, eta_max=5) 
        self._x, self._y = x, y
        self._energia = 0 
        
    def esegui_azione(self, acquario):
        self.invecchia()
        if not self._vivo:
             acquario.cambia_ph(-0.1)
             print(f"💨 {self._nome}: decomposizione completata.")

class PescePiccolo(Pesce):
    def __init__(self, nome):
        super().__init__(nome, eta_max=15)
        self._energia = 20

    def esegui_azione(self, acquario):
        try: 
            if not self._vivo: 
                raise PesceMortoError(f"{self._nome} è morto")
            self._energia -= self._check_parametri_ambientali(acquario)
                
            if acquario.get_livello_ossigeno() < 5: 
                raise LivelloOssigenoBassoError("Boccheggia per O2 basso")
            acquario.diminuisci_ossigeno(1) #respiro normale

            # Ricerca predatori e cibo
            predatore, cibo = None, None
            d_min_p, d_min_c = 100, 100
            
            for o in acquario.get_organismi():
                if o is self: #skippo se sto guardando me stesso
                    continue
                d = math.sqrt((self._x - o._x)**2 + (self._y - o._y)**2) #teorema di pitagora
                if isinstance(o, PescePredatore) and o.is_vivo() and d < 4 and d < d_min_p: #scappo dai predatori
                    d_min_p, predatore = d, o
                if (isinstance(o, Pianta) or isinstance(o, Cibo)) and o.is_vivo() and d < d_min_c: #vado verso il cibo
                    d_min_c, cibo = d, o

            if predatore: 
                self._nuota_via_da(predatore._x, predatore._y)
                self._energia -= 1 #perdo più energia scappando (perchè il pesce è proprio spaventato ahiahiahi)
            elif cibo: 
                self._nuota_verso(cibo._x, cibo._y)
            else: 
                self._nuota_casuale()

            # Mangia
            ha_mangiato = False
            prob = self._calcola_probabilita_cibo(acquario)
            for o in acquario.get_organismi():
                if (isinstance(o, Pianta) or isinstance(o, Cibo)) and o.is_vivo():
                    if abs(self._x - o._x) <= 1 and abs(self._y - o._y) <= 1: #controllo se il cibo è vicino
                        if bomberone.random() < prob:
                            o._vivo = False
                            self._energia += 5
                            print(f"🍴 {self._nome} ha mangiato {o.get_nome()}")
                            ha_mangiato = True
                            break

            if not ha_mangiato and self._energia <= 0:
                self._vivo = False
                raise PesceMortoError("Fame")
            
            if self._energia >= 20 and self._eta >= 3 and bomberone.random() < 0.5: #il pesce partorisce (amazing!)
                self._energia -= 5
                nuovo = PescePiccolo(f"{self._nome}_jr")
                nuovo._x, nuovo._y = self._x, self._y
                acquario.aggiungi_organismo(nuovo) 
                print(f"🐣 {self._nome} ha partorito {nuovo.get_nome()}")

            self.invecchia() #è triste invecchiare ma purtroppo tocca a tutti

        except (LivelloOssigenoBassoError, TemperaturaCriticaError, PHCriticoError) as e:
            self._vivo = False
            raise PesceMortoError(str(e)) #passiamo solo il testo dell'errore
        #except PesceMortoError: 
            #raise 

class PescePredatore(Pesce):
    def __init__(self, nome):
        super().__init__(nome, eta_max=20)
        self._energia = 30

    def esegui_azione(self, acquario):
        try:
            if not self._vivo: 
                raise PesceMortoError("Morto")
            self._energia -= self._check_parametri_ambientali(acquario)

            if acquario.get_livello_ossigeno() < 5: 
                raise LivelloOssigenoBassoError("Soffocamento")
            acquario.diminuisci_ossigeno(2) #i predatori consumano più ossigeno

            # Cerca prede (gnam gnam)
            target, d_min = None, 100
            for o in acquario.get_organismi():
                if isinstance(o, PescePiccolo) and o.is_vivo():
                    d = math.sqrt((self._x - o._x)**2 + (self._y - o._y)**2)
                    if d < d_min: d_min, target = d, o
            
            if target: 
                self._nuota_verso(target._x, target._y) #andiam, andiam, andiamo a cacciar
                self._energia -= 2 #perdo più energia cacciando (devo essere veloce)
            else: 
                self._nuota_casuale()
                self._energia -= 1

            ha_mangiato = False
            if target and abs(self._x - target._x) <= 1 and abs(self._y - target._y) <= 1: #se la preda è vicina mangio
                if bomberone.random() < self._calcola_probabilita_cibo(acquario):
                    target._vivo = False
                    self._energia += 15
                    print(f"🦈 {self._nome} HA SBRANATO {target.get_nome()}")
                    ha_mangiato = True

            if not ha_mangiato and self._energia <= 0:
                self._vivo = False
                raise PesceMortoError("Fame")

            self.invecchia() # :(
        except (LivelloOssigenoBassoError, TemperaturaCriticaError, PHCriticoError) as e:
            self._vivo = False
            raise PesceMortoError(str(e))
        #except PesceMortoError: 
        #    raise

class Gamberetto(Pesce):
    def __init__(self, nome):
        super().__init__(nome, eta_max=15)
        self._energia = 50

    def esegui_azione(self, acquario):
        try:
            if not self._vivo: 
                raise PesceMortoError("Morto")
            self._energia -= self._check_parametri_ambientali(acquario)
            if acquario.get_livello_ossigeno() < 5: 
                raise LivelloOssigenoBassoError("Soffocamento")
            acquario.diminuisci_ossigeno(1) #respiro normale

            target, d_min = None, 100 #distanza dalle carcasse
            for o in acquario.get_organismi(): 
                if isinstance(o, PesceMorto): 
                    d = math.sqrt((self._x - o._x)**2 + (self._y - o._y)**2)
                    if d < d_min: d_min, target = d, o
            
            if target: self._nuota_verso(target._x, target._y) #vado verso la carcassa
            else: self._nuota_casuale()
            self._energia -= 1

            ha_mangiato = False
            if target and abs(self._x - target._x) <= 1 and abs(self._y - target._y) <= 1: #mangio la carcassa
                 target._vivo = False 
                 self._energia += 10
                 print(f"🦐 {self._nome} ha ripulito {target.get_nome()}")
                 ha_mangiato = True
            
            if not ha_mangiato and self._energia <= 0:
                self._vivo = False
                raise PesceMortoError("Fame")
            self.invecchia()
        except (LivelloOssigenoBassoError, TemperaturaCriticaError, PHCriticoError) as e:
            self._vivo = False
            raise PesceMortoError("Ambiente ostile")
        #except PesceMortoError: 
        # raise