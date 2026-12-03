import os
import random
import socketserver

FLAG = os.environ.get("FLAG", "CIEL{flag_de_test}")
NB_QUESTIONS = 10
DELAI = 2.0  # secondes accordées pour chaque réponse
MOTS = ["reseau", "routeur", "pare-feu", "serveur", "protocole", "passerelle"]

OPERATIONS = {
    "+": lambda a, b: a + b,
    "-": lambda a, b: a - b,
    "*": lambda a, b: a * b,
}


def generer_question():
    """Retourne un tuple (énoncé, réponse attendue)."""
    if random.choice(["calcul", "mot"]) == "calcul":
        a, b = random.randint(10, 99), random.randint(10, 99)
        operateur = random.choice(list(OPERATIONS))
        resultat = OPERATIONS[operateur](a, b)
        return f"Combien font {a} {operateur} {b} ?", str(resultat)
    mot = random.choice(MOTS)
    return f"Écris à l'envers le mot : {mot}", mot[::-1]


class Defi(socketserver.StreamRequestHandler):
    timeout = DELAI  # durée maximale d'attente d'une ligne de réponse

    def envoyer(self, texte):
        self.wfile.write((texte + "\n").encode("utf-8"))

    def handle(self):
        self.envoyer("=== Défi de rapidité Cogip ===")
        self.envoyer(f"Réponds à {NB_QUESTIONS} questions, {DELAI:.0f} secondes maximum par question.")
        for numero in range(1, NB_QUESTIONS + 1):
            enonce, attendue = generer_question()
            self.envoyer(f"Question {numero}/{NB_QUESTIONS} : {enonce}")
            try:
                reponse = self.rfile.readline().decode("utf-8", errors="ignore").strip()
            except TimeoutError:
                self.envoyer("Trop lent ! Fin de la connexion.")
                return
            if reponse != attendue:
                self.envoyer("Mauvaise réponse. Fin de la connexion.")
                return
            self.envoyer("Bonne réponse !")
        self.envoyer(f"Bravo ! Voici ton flag : {FLAG}")


class Serveur(socketserver.ThreadingTCPServer):
    allow_reuse_address = True
    daemon_threads = True


if __name__ == "__main__":
    with Serveur(("0.0.0.0", 4000), Defi) as serveur:
        print("Serveur en écoute sur le port 4000", flush=True)
        serveur.serve_forever()
