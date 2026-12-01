class Engine:

    def accelerate(self):
        print('car acceleration')


    def Break(self):
        print('car breaking')


class Seltos(Engine):

    def ventilatedseat(self):
        print('car has ventilated seat')


class Creata(Engine):
    def Airbags(self):
        print('car has Airbas')


print('*'*10,'SeltosHTX car','*'*10)
SeltosHTX = Seltos()
SeltosHTX.accelerate()
SeltosHTX.Break()
SeltosHTX.ventilatedseat()


print('*'*10,'SeltosHTO car' , '*'*10)
SeltosHTO = Seltos()
SeltosHTO.accelerate()
SeltosHTO.Break()
SeltosHTO.ventilatedseat()

print('*'*10,'CreataPetrol car','*'*10)
CreataPetrol = Creata()
CreataPetrol.accelerate()
CreataPetrol.Break()
CreataPetrol.Airbags()