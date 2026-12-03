#!/bin/sh
set -e

WORK=/tmp/work
DEPOT="$REPO_BASE/cogip-api.git"

rm -rf "$WORK" "$DEPOT"
mkdir -p "$WORK" "$REPO_BASE"
cd "$WORK"

git init -q -b main
git config user.name "Jean Dev"
git config user.email "jean.dev@cogip.local"

# Commit 1 : projet de départ
cat > README.md <<EOT
# cogip-api
Client Python pour l'API interne de la Cogip.
EOT
cat > client.py <<EOT
import config
import urllib.request

def appeler(endpoint):
    requete = urllib.request.Request(
        config.API_URL + endpoint,
        headers={"Authorization": "Bearer " + config.API_KEY},
    )
    return urllib.request.urlopen(requete).read()
EOT
git add .
git commit -q -m "Initial commit : client API"

# Commit 2 : l'erreur, la clé est écrite en clair
cat > config.py <<EOT
API_URL = "https://api.cogip.local/v1/"
API_KEY = "$FLAG"
EOT
git add .
git commit -q -m "Ajout de la configuration de l'API"

# Commit 3 : du bruit pour que l'historique ne soit pas trop évident
cat >> README.md <<EOT

## Utilisation
    import client
    client.appeler("employes")
EOT
git add .
git commit -q -m "Documentation d'utilisation"

# Commit 4 : le développeur retire la clé (mais elle reste dans l'historique)
cat > config.py <<EOT
import os

API_URL = "https://api.cogip.local/v1/"
API_KEY = os.environ["COGIP_API_KEY"]
EOT
git add .
git commit -q -m "Oups : suppression de la cle d'API du code"

# Dépôt nu exposé par git daemon
git clone -q --bare "$WORK" "$DEPOT"
rm -rf "$WORK"
echo "Depot pret : $DEPOT"
