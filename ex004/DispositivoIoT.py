class DispositivoIoT:
    def __init__(self, nome, bateria):
        self.nome = nome

        if 0 <= bateria <= 100:
            self.bateria = bateria
        else:
            self.bateria = 0