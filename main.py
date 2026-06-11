class Funcionario:
    def __init__(self, nome, idade, tempo_empresa):
        self.nome = nome
        self.idade = idade
        self.tempo_empresa = tempo_empresa 
        self.salario = 0
    
    def apresentar(self):
        return f"Sou {self.nome} tenho {self.idade}"
    def aumentarTempo(self):
        self.tempo_empresa += 1
        if self.tempo_empresa % 2 == 0 and self.tempo_empresa > 0:
            self.salario += 500
            
class Operacional(Funcionario):
    def __init__(self, nome, idade, tempo_empresa):
        super().__init__(nome, idade, tempo_empresa)
        self.salario = 2000
        self.nivel = "operador"
        
    def aumentarTempo(self):
        super().aumentarTempo()
        if self.tempo_empresa == 3:
            self.salario *= 1.2
            self.nivel = "Gerente"
        elif self.tempo_empresa ==6:
            self.salario = self.salario + (self.salario * 0.4)
            self.nivel = "coordenador"
    
    def apresentar(self):
        return f"{super().apresentar()} sou {self.nivel} e recebo {self.salario} e tenho {self.tempo_empresa} anos na empresa"
    
class Ti(Funcionario):
    def __init__(self, nome, idade, tempo_empresa):
        super().__init__(nome, idade, tempo_empresa)
        self.salario = 3000
        self.nivel = "Junior"
        
    def aumentarTempo(self):
        super().aumentarTempo()
        if self.tempo_empresa == 3:
            self.salario = self.salario + (self.salario * 0.3)
            self.nivel = "Pleno"
        elif self.tempo_empresa ==6:
            self.salario = self.salario + (self.salario * 0.6)
            self.nivel = "Senior"
    
    def apresentar(self):
        return f"{super().apresentar()} sou {self.nivel} e recebo {self.salario} e tenho {self.tempo_empresa} anos na empresa"