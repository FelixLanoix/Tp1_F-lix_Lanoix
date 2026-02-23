def tokenize(expression: str) -> list[str]:
    tokens = expression.split()
    return tokens

def infix_to_postfix(tokens: list[str]) -> list[str]:
    tokens_postfix = []
    operateurs = []
    priorité = {'+': 1, '-': 1, '*': 2, '/': 2} # donner une priorité aux opérateurs
    for i in tokens:
        if i.isdigit():  #c'est ce que j'ai trouvé sur internet pour vérifier si c'est un nombre
            tokens_postfix.append(i)
        elif i in priorité:
            while (operateurs and operateurs[-1] in priorité and priorité[operateurs[-1]] >= priorité[i]): 
                tokens_postfix.append(operateurs.pop())
            operateurs.append(i)
        elif i == '(':
            operateurs.append(i)
        elif i == ')':
            while operateurs and operateurs[-1] != '(':
                tokens_postfix.append(operateurs.pop())
            operateurs.pop() 
    while operateurs:
        tokens_postfix.append(operateurs.pop())
    return tokens_postfix

def evaluate_postfix(tokens_postfix: list[str]) -> float:
    tokens_final = []
    for i in tokens_postfix:
        if i.isdigit():
            tokens_final.append(i)
        else:
            b = tokens_final.pop()
            a = tokens_final.pop()
            if i == '+':
                tokens_final.append(a + b)  #il faut les inverser pour que ça marche, sinon ça ne fait pas la bonne opération
            elif i == '-':                    #par exemple, 3-2 et 2-3 ne donnent pas pareil
                tokens_final.append(a - b)
            elif i == '*':
                tokens_final.append(a * b)
            elif i == '/':
                tokens_final.append(a / b)

            tokens_final.append(i)
        print(tokens_final)
    return tokens_final[0]


print(evaluate_postfix(infix_to_postfix(tokenize("3 + 4 * 2 / ( 1 - 5 )"))))



