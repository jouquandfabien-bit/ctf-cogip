import os
import pymysql
from flask import Flask, render_template_string, request

app = Flask(__name__)

PAGE = """
<!doctype html>
<html lang="fr">
<head><meta charset="utf-8"><title>Intranet Cogip</title></head>
<body>
  <h1>Intranet Cogip</h1>
  {% if user %}
    <h2>Bienvenue {{ user }}</h2>
    <p>Message du jour : {{ secret }}</p>
    <p><a href="/">Déconnexion</a></p>
  {% else %}
    <form method="post" action="/">
      <label>Identifiant <input name="username"></label><br>
      <label>Mot de passe <input name="password" type="password"></label><br>
      <button type="submit">Connexion</button>
    </form>
    {% if erreur %}<p><strong>{{ erreur }}</strong></p>{% endif %}
  {% endif %}
</body>
</html>
"""


def get_connection():
    return pymysql.connect(
        host=os.environ["DB_HOST"],
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"],
        database=os.environ["DB_NAME"],
        charset="utf8mb4",
    )


@app.route("/", methods=["GET", "POST"])
def index():
    user, secret, erreur = None, None, ""
    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")

        # VULNÉRABILITÉ VOLONTAIRE : concaténation directe dans la requête SQL
        requete = (
            "SELECT username, secret FROM users "
            f"WHERE username = '{username}' AND password = '{password}'"
        )
        try:
            connexion = get_connection()
            with connexion.cursor() as curseur:
                curseur.execute(requete)
                ligne = curseur.fetchone()
            connexion.close()
            if ligne:
                user, secret = ligne
            else:
                erreur = "Identifiants incorrects"
        except pymysql.MySQLError:
            erreur = "Erreur interne"
    return render_template_string(PAGE, user=user, secret=secret, erreur=erreur)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)