excelente = 0
bom = 0
ruim = 0

for i in range(10):
    print("Pesquisa de opinião", i+1)
    
    nome = input("Digite o nome: ")
    idade = int(input("Digite a idade: "))
    
    print("Opinião sobre o atendimento:")
    print("1 - excelente")
    print("2 - bom")
    print("3 - ruim")
    
    opiniao = int(input("Digite a opção: "))
    
    
    if opiniao == 1:
        excelente += 1
    elif opiniao == 2:
        bom += 1
    elif opiniao == 3:
        ruim += 1
    else:
        print("Opção inválida!")


print("Resultado da pesquisa")
print("Quantidade de excelente:", excelente)
print("Quantidade de bom:", bom)
print("Quantidade de ruim:", ruim)