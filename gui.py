import tkinter as tk
from shunting_yard import tokenize, infix_to_postfix, evaluate_postfix

#J'ai fait la gestion d'erreur ici car je ne voulais pas modifier shunting yard qui a été dur a faire marcher
#et je ne voulais pas le briser

def calculer_expression():
    try:
        expression = champ_entree.get()
        tokens = tokenize(expression)
        postfix = infix_to_postfix(tokens)
        if tokens.count('(') != tokens.count(')'):
            raise ValueError("Erreur de parenthèses non-appariées")
        for token in tokens:
            if token not in ['+', '-', '*', '/', '(', ')']:
                try:
                    float(token)
                except ValueError:
                    if all(c.isdigit() or c == '.' for c in token): #je ne savais pas comment faire donc j'ai cherché sur internet, c'est pour ça que c'est écris bizzarrement, mais je n'avais pas d'autre idée
                        raise ValueError("Erreur de nombre mal formé")
                    else:
                        raise ValueError("Erreur d'opérateur inconnu")
        for i in range(len(tokens)-1):
            if tokens[i] in ['+', '-', '*', '/'] and tokens[i+1] in ['+', '-', '*', '/']:
                raise ValueError("Erreur d'opérateurs consécutifs")
            
        postfix = infix_to_postfix(tokens)

        try:
            resultat = evaluate_postfix(postfix)
        except ZeroDivisionError:
            raise ValueError("Erreur de division par zéro")
        
        expression_postfix.set(' '.join(postfix)) #ce que j'ai trouvé qui est un peu l'opposé de split
        resultat_calcul.set(resultat)
    except ValueError as e:
        expression_postfix.set("")
        resultat_calcul.set("")
        message_erreur.set(e)
    except Exception:
        expression_postfix.set("")
        resultat_calcul.set("")
        message_erreur.set("Erreur inconnue")

fenetre = tk.Tk()
fenetre.title("Calculatrice avec Shunting Yard")

expression_initiale = tk.StringVar()
expression_postfix = tk.StringVar()
resultat_calcul = tk.StringVar()
message_erreur = tk.StringVar()

bouton_calculer = tk.Button(fenetre, text="Calculer", command=calculer_expression)

etiquette_expression = tk.Label(fenetre, text="Entrez votre expression :")
champ_entree = tk.Entry(fenetre, textvariable=expression_initiale)

etiquette_postfix = tk.Label(fenetre, text="Expression en notation postfixée :")
champ_postfix = tk.Label(fenetre, textvariable=expression_postfix)

etiquette_resultat = tk.Label(fenetre, text="Résultat :")
champ_resultat = tk.Label(fenetre, textvariable=resultat_calcul)

etiquette_erreur = tk.Label(fenetre, textvariable=message_erreur, fg="red")

etiquette_expression.pack()
champ_entree.pack()
bouton_calculer.pack()
etiquette_postfix.pack()
champ_postfix.pack()
etiquette_resultat.pack()
champ_resultat.pack()
etiquette_erreur.pack()


fenetre.mainloop()