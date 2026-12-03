#!/bin/bash
set -e

BASE="${BASE:-/home/bob/Documents}"
FLAG="${FLAG:-CIEL{flag_de_test}}"

SERVICES="Direction RH Comptabilite Reseau Commercial Projets Support"
ANNEES="2019 2020 2021 2022 2023"
SUJETS="compte-rendu budget planning inventaire procedure bilan notes"

rm -rf "$BASE"
mkdir -p "$BASE"

# --- Bruit : arborescence volumineuse de fichiers normaux ---
for service in $SERVICES; do
  for annee in $ANNEES; do
    dossier="$BASE/$service/Archives/$annee"
    mkdir -p "$dossier"
    for sujet in $SUJETS; do
      # 1 fichier sur 2 seulement, pour une arborescence irrégulière
      if [ $((RANDOM % 2)) -eq 0 ]; then
        fichier="$dossier/${sujet}_${annee}.txt"
        {
          echo "Service : $service - Annee : $annee"
          echo "Sujet : $sujet"
          echo "Document interne de la Cogip, sans interet particulier."
          echo "Reference : REF-$RANDOM-$RANDOM"
        } > "$fichier"
      fi
    done
  done
done

# --- Le secret : dossier caché + fichier caché + Base64 ---
CACHE="$BASE/Reseau/Archives/2021/.sauvegarde_old"
mkdir -p "$CACHE"
printf '%s' "$FLAG" | base64 > "$CACHE/.note_admin"

# --- Un fichier caché "leurre" sans intérêt ---
echo "cache_navigateur=vide" > "$BASE/Direction/.config_local"

# --- L'indice, placé hors de Documents ---
cat > "$(dirname "$BASE")/LISEZMOI.txt" <<EOT
Bienvenue sur le serveur de la Cogip.
Un administrateur a oublie un secret quelque part dans le dossier Documents.
Retrouvez-le : il a la forme CIEL{...}
EOT

echo "Arborescence prete dans $BASE"
