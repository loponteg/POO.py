#------------------------------------------------------Exercício 1------------------------------------------------------#
class pessoas:
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade

    def falar(self):
        print(f'{self.nome} está falando...')

    def envelhecer(self):
        self.idade += 1



    def apresentar(self):
        print(f'Olá, meu nome é {self.nome} e tenho {self.idade} anos.')

    def fazer_aniversario(self):
        self.idade += 1

p1 = pessoas("Cauan", 20)
p1.falar()
p1.apresentar()
p1.fazer_aniversario()


print('')
print('----')
print('')
p2 = pessoas("Gabriel", 21)
p2.falar()
p2.apresentar() 
p2.fazer_aniversario()


#------------------------------------------------------Exercício 2------------------------------------------------------#
#%%

class ContaBancaria:
    def __init__(self, titular, saldo=0):
        self.titular = titular
        self.saldo = saldo


    def nome_cont(self):
        print(f'Nome do titular: {self.titular}')
    
    def depositar(self, valor):
        if valor > 0:
            self.saldo += valor
            print(f'Depósito de R${valor:.2f} realizado com sucesso.')
        else:
            print('Valor de depósito inválido.')

    def sacar(self, valor):
        if 0 < valor <= self.saldo:
            self.saldo -= valor
            print(f'Saque de R${valor:.2f} realizado com sucesso.')
        else:
            print('Saldo insuficiente ou valor inválido para saque.')

    def consultar_saldo(self):
        print(f'Saldo atual: R${self.saldo:.2f}')



cont= ContaBancaria("Cauan", 1000)

cont.nome_cont()
cont.consultar_saldo()
cont.depositar(500) 
cont.consultar_saldo()
cont.sacar(300)
cont.consultar_saldo()



# %%


#------------------------------------------------------Exercício 3------------------------------------------------------#


class Retangulo:
    def __init__(self, largura, altura):
        self.largura = largura
        self.altura = altura

    def area(self):
        return self.largura * self.altura

    def perimetro(self):
        return 2 * (self.largura + self.altura)

   

ret = Retangulo(5, 3)
print(f'Área: {ret.area()}')
print(f'Perímetro: {ret.perimetro()}')



# %%


#------------------------------------------------------Exercício 4------------------------------------------------------#
class Aluno:   
    def __init__(self, nome, notas=None):
        self.nome = nome
        self.notas = notas if len(notas)!=0 else []

    
    def add_nota(self, valor):
        self.notas.append(valor)
    
    
    def media(self):
        return sum(self.notas) / len(self.notas) if self.notas else 0

    def aprovado(self):
        return self.media() >= 7.0
    
    
    def info(self):
        status = "Aprovado" if self.aprovado() else "Reprovado"
        print(f'Aluno: {self.nome}, Média: {self.media():.2f}, Status: {status}')



aluno = Aluno("Cauan", [8, 6.5, 7.5])
aluno.info()



# %%