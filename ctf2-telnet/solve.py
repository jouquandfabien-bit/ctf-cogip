import re
import socket

HOTE, PORT = "localhost", 4000

with socket.create_connection((HOTE, PORT)) as connexion:
    flux = connexion.makefile("rw", encoding="utf-8", newline="\n")
    for ligne in flux:
        ligne = ligne.strip()
        print("<<", ligne)

        calcul = re.search(r"Combien font (\d+) ([+\-*]) (\d+)", ligne)
        mot = re.search(r"Écris à l'envers le mot : (\S+)", ligne)

        reponse = None
        if calcul:
            a, op, b = int(calcul[1]), calcul[2], int(calcul[3])
            reponse = str({"+": a + b, "-": a - b, "*": a * b}[op])
        elif mot:
            reponse = mot[1][::-1]

        if reponse is not None:
            print(">>", reponse)
            flux.write(reponse + "\n")
            flux.flush()

        if "CIEL{" in ligne:
            break
