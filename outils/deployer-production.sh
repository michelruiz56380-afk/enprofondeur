#!/usr/bin/env bash
# Met en ligne le site sur https://enprofondeur.fr (PRODUCTION).
#
# ⚠ Remplace TOUT le contenu actuel du domaine (dont l'ancien WordPress).
#   Avant la première mise en ligne : télécharger une sauvegarde dans hPanel.
#
# Contrairement au site de test : pas de noindex ; robots.txt, sitemap.xml
# et .htaccess de production (https, redirections des anciennes adresses,
# page 404, cache) sont inclus.
set -euo pipefail

USERNAME="u537196489"
DOMAIN="enprofondeur.fr"
API="https://developers.hostinger.com/api/hosting/v1"
REPO="$(git -C "$(dirname "$0")/.." rev-parse --show-toplevel)"
WORK="$(mktemp -d)"; trap 'rm -rf "$WORK"' EXIT
AUTH=(); [ -n "${HOSTINGER_API_TOKEN:-}" ] && AUTH=(-H "Authorization: Bearer $HOSTINGER_API_TOKEN")

[ "${1:-}" = "--oui-je-confirme" ] || { echo "Ajoutez --oui-je-confirme pour publier sur $DOMAIN."; exit 1; }
cd "$REPO"
[ -z "$(git status --porcelain)" ] || { echo "Des modifications ne sont pas enregistrées (commit) : arrêt."; exit 1; }
grep -l 'name="robots" content="noindex' ./*.html | grep -qv '404.html' && { echo "Une page contient noindex : arrêt."; exit 1; }

echo "1/3  Archive…"
mkdir "$WORK/site"
cp ./*.html robots.txt sitemap.xml .htaccess "$WORK/site/"
cp -r assets img "$WORK/site/"
(cd "$WORK/site" && zip -qr "$WORK/site.zip" . -x '.DS_Store')
SIZE=$(wc -c < "$WORK/site.zip" | tr -d ' ')

echo "2/3  Envoi et déploiement sur $DOMAIN…"
UP=$(curl -sSf "${AUTH[@]}" -X POST "$API/files/upload-urls" -H "Content-Type: application/json" \
  -d "{\"username\":\"$USERNAME\",\"domain\":\"$DOMAIN\"}")
URL=$(python3 -c 'import json,sys;print(json.load(sys.stdin)["url"])' <<<"$UP")
AK=$(python3 -c 'import json,sys;print(json.load(sys.stdin)["auth_key"])' <<<"$UP")
RK=$(python3 -c 'import json,sys;print(json.load(sys.stdin)["rest_auth_key"])' <<<"$UP")
H=(-H "X-Auth: $AK" -H "X-Auth-Rest: $RK" -H "Tus-Resumable: 1.0.0")
curl -sSf -o /dev/null -X POST "$URL/site.zip?override=true" "${H[@]}" -H "Upload-Length: $SIZE" -H "Upload-Offset: 0"
curl -sSf -o /dev/null -X PATCH "$URL/site.zip?override=true" "${H[@]}" \
  -H "Content-Type: application/offset+octet-stream" -H "Upload-Offset: 0" --data-binary "@$WORK/site.zip"
curl -sSf "${AUTH[@]}" -X POST "$API/accounts/$USERNAME/websites/$DOMAIN/deploy" \
  -H "Content-Type: application/json" -d '{"archive_path":"site.zip"}' >/dev/null

echo "3/3  Cache et vérifications…"
sleep 15
curl -sSf "${AUTH[@]}" -X DELETE "$API/accounts/$USERNAME/websites/$DOMAIN/cache/clear" >/dev/null || true
curl -sSf "${AUTH[@]}" -X DELETE "$API/accounts/$USERNAME/websites/$DOMAIN/cdn/purge" >/dev/null || true
sleep 5
for u in / /about.html /coaching.html /temoignages.html /evenements.html /mentions-legales.html /sitemap.xml /robots.txt; do
  printf "  %-24s %s\n" "$u" "$(curl -s -o /dev/null -w '%{http_code}' "https://$DOMAIN$u?v=$(date +%s)")"
done
for u in /about/ /coaching/ /temoignages/; do
  printf "  %-24s %s\n" "$u" "$(curl -s -o /dev/null -w '%{http_code} -> %{redirect_url}' "https://$DOMAIN$u")"
done
