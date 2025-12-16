from base import Organismo

class Pianta(Organismo):
    def __init__(self, nome):
        super().__init__(nome, eta_max=50)

    def esegui_azione(self, acquario):
        if self._vivo:
            luce = acquario.get_luce()
            if luce=="Alta":
                prod = 15 
            elif luce=="Bassa":
                prod=2 
            else:
                prod=5
            acquario.aumenta_ossigeno(prod)
            self.invecchia()
            if not self._vivo: 
                print(f"🍂 {self._nome} è appassita.")