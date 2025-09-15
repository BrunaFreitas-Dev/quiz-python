print("Bem vindo(a) ao super quiz jurássico!")
answer_user = input("Gostaria de testar o seu conhecimento jurássico? (S/N)")

if answer_user != "S":
    quit()

score = 0  

print("Começando...") 
print("1 - Qual destes dinossauros possuía um pescoço extremamente longo, facilitando alcançar árvores altas durante o Jurássico? \n (A) Stegosaurus \n (B) Brachiosaurus \n (C) Velociraptor \n (D) Pteranodon \n")
answer_1 = input("Resposta:")

if answer_1 == "B":
    print("Oba, resposta correta!")
    score = score + 1
else:
    print("Que pena, resposta errada!")


print("2 - Qual destes dinossauros era um herbívoro típico do período Jurássico \n (A) Tyrannosaurus rex \n (B) Velociraptor \n (C) Brachiosaurus \n (D) Spinosaurus \n")
answer_2 = input("Resposta:")

if answer_2 == "C":
    print("Oba, resposta correta!")
    score = score + 1
else:
    print("Que pena, resposta errada!")


print("3 - Qual característica é típica dos pterossauros, que viveram durante o Jurássico? \n (A) Escamas afiadas \n (B) Capacidade de voo \n (C) Presença de placas ósseas nas costas \n (D) Alimentação exclusivamente carnívora \n")
answer_3 = input("Resposta:")

if answer_3 == "B":
    print("Oba, resposta correta!")
    score = score + 1
else:
    print("Que pena, resposta errada!")


print("4 - O que levou à grande diversidade de dinossauros durante o Jurássico? \n (A) Mudanças climáticas favoráveis e florestas densas \n (B) Extinção de todos os predadores \n (C) Formação de desertos áridos \n (D) Baixa disponibilidade de alimentos \n")
answer_4 = input("Resposta:")

if answer_4 == "A":
    print("Oba, resposta correta!")
    score = score + 1
else:
    print("Que pena, resposta errada!")


print("5 - Qual é o nome do famoso dinossauro carnívoro do Jurássico, muitas vezes confundido com o T. rex? \n (A) Allosaurus \n (B) Velociraptor \n (C) Triceratops \n (D) Diplodocus \n")
answer_5 = input("Resposta:")

if answer_5 == "A":
    print("Oba, resposta correta!")
    score = score + 1
else:
    print("Que pena, resposta errada!") 

print(f"Quiz finalizado.... Esses são os seus pontos: {score}/5 ")               