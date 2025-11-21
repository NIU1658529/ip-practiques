"""
Created on Fri Nov 21 11:11:07 2025

@author: mikae
"""

class Carta:
    VALORS = ('As', '2', '3', '4', '5', '6', '7', '8', '9',
    'Sota', 'Cavall', 'Rei')
    PALS = ('Bastos', 'Copes', 'Espases', 'Oros')
    def __init__(self, numero, pal):
        assert (0<=numero<=11), "Error: valor del número de la carta incorrecte"
        assert (0 <= pal <= 3), "Error: Valor del pal de la carta incorrecte"
        self._numero = numero
        self._pal = pal
    def set_numero(self, numero):
        assert (0 <= numero <= 11), "Error: Valor del número de la carta incorrecte"
        self._numero = numero
    def set_pal(self, pal):
        assert (0 <= pal <= 3), "Error: Valor del pal de la carta incorrecte"
        self._pal = pal
    def get_numero(self, numero):
        return numero
    def get_pal(self, pal):
        return pal
    def __str__(self):
        cad = f"{Carta.VALORS [self._numero]} de { Carta.PALS[self._pal]}"
        return cad
    def __gt__(self, other):
        
        if(self._numero > other._numero ):
            return True
        elif(self._numero == other._numero):
            if(other._pal > self._pal):
                return True
            else:
                return False
        else:
            return False
            
        
