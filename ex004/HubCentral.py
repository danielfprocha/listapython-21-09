class HubCentral:
    def __init__(self):
        self.dispositivos = []

    def adicionar_dispositivo(self, dispositivo):
        self.dispositivos.append(dispositivo)

    def relatorio_bateria_baixa(self):
        relatorio = ""

        for dispositivo in self.dispositivos:
            if dispositivo.bateria < 20:
                relatorio += dispositivo.nome + "\n"

        return relatorio