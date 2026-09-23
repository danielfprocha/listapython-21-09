class LuminariaSmart:
    def __init__(self, id, esta_ligada, intensidade):
        self.id = id
        self.esta_ligada = esta_ligada
        self.intensidade = intensidade

    def inverter(self): 
        if self.esta_ligada == False:
            self.esta_ligada = True
        else:
            self.esta_ligada = False

    def ajustar_intensidade(self, nova_intensidade):
        if nova_intensidade >= 0 and nova_intensidade <= 100:
            self.intensidade = nova_intensidade
        else: 
            print ("A intensidade da LumináriaSmart deve ser de 0 a 100!")