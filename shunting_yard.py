def tokenize(expression: str) -> list[str]:
    tokens = []
    current_token = ""
    for i in expression:
        if i.isdigit() or i == ".":
            current_token += i
        else:
            if current_token != "":
                tokens.append(current_token)
                current_token = ""
            if i in ['+', '-', '*', '/', '(', ')']:
                tokens.append(i)
                current_token = ""
    if current_token != "":
        tokens.append(current_token)
    return tokens

def infix_to_postfix(tokens: list[str]) -> list[str]:
    tokens_postfix = []
    operateurs = []
    priorité = {'+': 1, '-': 1, '*': 2, '/': 2} # donner une priorité aux opérateurs
    for i in tokens:
        if i.replace(".","",1).isdigit():  #c'est ce que j'ai trouvé sur internet pour vérifier si c'est un nombre a virgule, je ne savais pas comment sinon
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
        if i.replace(".","",1).isdigit():  #même chose que en haut c'est ce que j'ai trouvé pour les nombres a virgule
            tokens_final.append(float(i))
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

    return tokens_final[0]


print(evaluate_postfix(infix_to_postfix(tokenize("3 + 4 * 2 / ( 1 - 5 )"))))



