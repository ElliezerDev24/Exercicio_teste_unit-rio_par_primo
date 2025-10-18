import unittest 
from parImpar import eh_par, eh_primo
#Teste unitário para as funções eh_par(n) e eh_primo(n).

class TesteParImpar(unittest.TestCase):
    def test(self):
        self.assertTrue(eh_par(2))


        self.assertFalse(eh_par(3))


        self.assertTrue(eh_primo(7))
   

        self.assertFalse(eh_primo(9))


        self.assertFalse(eh_primo(1))



