import random as bomberone

#classe organismo da cui ereditano tutte le altre
class Organismo:
    def __init__(self, nome, eta_max):
        self._nome = nome
        self._eta_max = eta_max
        self._vivo = True
        self._energia = 10
        self._x = bomberone.randint(0, 19)
        self._y = bomberone.randint(0, 19)
        self._eta = bomberone.randint(0, int(eta_max / 2)) if eta_max > 0 else 0

    def invecchia(self):
        self._eta += 1
        if self._eta >= self._eta_max and self._eta_max > 0:
            self._vivo = False

    def esegui_azione(self, acquario):
        pass

    def is_vivo(self):
        return self._vivo

    def get_nome(self):
        return self._nome
    
#classe per il mangime
class Cibo(Organismo):
    def __init__(self, nome):
        super().__init__(nome, eta_max=10)
    
    def esegui_azione(self, acquario):
        pass