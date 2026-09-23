# Hub Central de gerenciamento da rede de dispositivos inteligentes.
# (a) Crie uma classe chamada DispositivoIoT com os atributos para armazenamento do nome e da quantidade de bateria, que deve oscilar entre zero e cem.
# (b) Crie uma classe chamada HubCentral, que possua um atributo para indicar os dispositivos conectados (lista vazia inicialmente) e um método para adicionar dispositivos que recebe um dispositivo como parâmetro, para inserir os dispositivos na lista.
# (c) Crie um método chamado relatorio_bateria_baixa(), que deve iterar sobre a lista de dispositivos conectados e crie uma string com o nome de todos os dispositivos, cuja bateria esteja abaixo de vinte porcento.
# (d) Crie ao menos três instâncias dos dispositivos iot com diferentes níveis de bateria, e os adicione ao hub centra. Execute o relatório.

from DispositivoIoT import DispositivoIoT
from HubCentral import HubCentral

dispositivo1 = DispositivoIoT("Luminária", 75)
dispositivo2 = DispositivoIoT("Câmera", 15)
dispositivo3 = DispositivoIoT("Sensor de temperatura", 8)

hub = HubCentral()

hub.adicionar_dispositivo(dispositivo1)
hub.adicionar_dispositivo(dispositivo2)
hub.adicionar_dispositivo(dispositivo3)

print(hub.relatorio_bateria_baixa())