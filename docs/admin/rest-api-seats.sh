#!/usr/bin/env bash
# rest-api-seats.sh - manage GitHub Copilot seats for ONE organization with the REST API.
#
# WARNING: "add-users" and "add-teams" PURCHASE seats and "remove-users" and "remove-teams"
# cancel them. These calls change your organization's bill. Run this script only if you
# are an organization owner who is authorized to change Copilot billing.
#
# Teaching copy for the fictional Trailhead Gear Rentals course. It was syntax-checked
# with "bash -n" and its two refusal checks were run offline. It has never called the API.
#
# Endpoints (public preview, checked 2026-12-04):
#   https://docs.github.com/en/rest/copilot/copilot-user-management
#     GET    /orgs/{org}/copilot/billing                  subscription, seat breakdown, policies
#     GET    /orgs/{org}/copilot/billing/seats            list seat assignments (per_page max 100)
#     POST   /orgs/{org}/copilot/billing/selected_users   body {"selected_usernames": [...]}
#     DELETE /orgs/{org}/copilot/billing/selected_users   body {"selected_usernames": [...]}
#     POST   /orgs/{org}/copilot/billing/selected_teams   body {"selected_teams": [...]}
#     DELETE /orgs/{org}/copilot/billing/selected_teams   body {"selected_teams": [...]}
#     GET    /orgs/{org}/members/{username}/copilot       seat details for one member
# Only organization owners can call them. A personal access token (classic) needs the
# manage_billing:copilot scope (read:org also works for the GET calls, admin:org for the rest).
# Removing a seat sets it to "pending cancellation": access ends with the billing cycle.
#
# Usage:
#   export GH_TOKEN=...            # read from the environment; never write a token in a file
#   export CONFIRM_ORG=YOUR-ORG    # must equal the organization argument, or the script stops
#   ./rest-api-seats.sh YOUR-ORG billing
#   ./rest-api-seats.sh YOUR-ORG list
#   ./rest-api-seats.sh YOUR-ORG seat USERNAME
#   ./rest-api-seats.sh YOUR-ORG add-users USERNAME [USERNAME...]
#   ./rest-api-seats.sh YOUR-ORG remove-users USERNAME [USERNAME...]
#   ./rest-api-seats.sh YOUR-ORG add-teams TEAM-NAME [TEAM-NAME...]
#   ./rest-api-seats.sh YOUR-ORG remove-teams TEAM-NAME [TEAM-NAME...]
#   ./rest-api-seats.sh YOUR-ORG list-gh          # the same list with the GitHub CLI

set -euo pipefail

API="https://api.github.com"
API_VERSION="2026-03-10"   # https://docs.github.com/en/rest/about-the-rest-api/api-versions

usage() {
  sed -n '2,34p' "$0" | sed 's/^# \{0,1\}//'
  exit 64
}

[ "$#" -ge 2 ] || usage
ORG="$1"
ACTION="$2"
shift 2

# Safety interlock: the caller must repeat the organization name in CONFIRM_ORG.
if [ "${CONFIRM_ORG:-}" != "$ORG" ]; then
  echo "Refusing to run: CONFIRM_ORG must equal the organization argument ('$ORG')." >&2
  exit 1
fi

if [ -z "${GH_TOKEN:-}" ]; then
  echo "Refusing to run: GH_TOKEN is not set in the environment." >&2
  exit 1
fi

# call METHOD PATH [JSON-BODY]
call() {
  local method="$1" path="$2" body="${3:-}"
  local args=(
    --silent --show-error --fail-with-body --location
    --request "$method"
    --header "Accept: application/vnd.github+json"
    --header "Authorization: Bearer ${GH_TOKEN}"
    --header "X-GitHub-Api-Version: ${API_VERSION}"
  )
  if [ -n "$body" ]; then
    args+=(--data "$body")
  fi
  curl "${args[@]}" "${API}${path}"
  echo
}

# json_array KEY VALUE... -> {"KEY":["VALUE",...]}
# User and team names may contain only letters, digits, hyphens, underscores and dots here.
json_array() {
  local key="$1"
  shift
  [ "$#" -ge 1 ] || usage
  local out="" name
  for name in "$@"; do
    case "$name" in
      *[!A-Za-z0-9._-]*)
        echo "Refusing to send unexpected characters in name: '$name'" >&2
        exit 1
        ;;
    esac
    out="${out:+$out,}\"$name\""
  done
  printf '{"%s":[%s]}' "$key" "$out"
}

case "$ACTION" in
  billing)
    call GET "/orgs/${ORG}/copilot/billing"
    ;;
  list)
    # First page only. Add &page=2 and so on, or use list-gh, for more than 100 seats.
    call GET "/orgs/${ORG}/copilot/billing/seats?per_page=100"
    ;;
  list-gh)
    # GitHub CLI variant. gh reads GH_TOKEN itself and follows pagination.
    gh api --paginate \
      -H "Accept: application/vnd.github+json" \
      -H "X-GitHub-Api-Version: ${API_VERSION}" \
      "/orgs/${ORG}/copilot/billing/seats?per_page=100"
    ;;
  seat)
    [ "$#" -eq 1 ] || usage
    call GET "/orgs/${ORG}/members/$1/copilot"
    ;;
  add-users)
    echo "Purchasing Copilot seats in '${ORG}' for: $*" >&2
    call POST "/orgs/${ORG}/copilot/billing/selected_users" "$(json_array selected_usernames "$@")"
    ;;
  remove-users)
    echo "Setting Copilot seats in '${ORG}' to pending cancellation for: $*" >&2
    call DELETE "/orgs/${ORG}/copilot/billing/selected_users" "$(json_array selected_usernames "$@")"
    ;;
  add-teams)
    echo "Purchasing Copilot seats in '${ORG}' for every member of: $*" >&2
    call POST "/orgs/${ORG}/copilot/billing/selected_teams" "$(json_array selected_teams "$@")"
    ;;
  remove-teams)
    echo "Setting Copilot seats in '${ORG}' to pending cancellation for teams: $*" >&2
    call DELETE "/orgs/${ORG}/copilot/billing/selected_teams" "$(json_array selected_teams "$@")"
    ;;
  *)
    usage
    ;;
esac
