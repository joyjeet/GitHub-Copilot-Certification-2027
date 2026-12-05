#!/usr/bin/env bash
# Run the Trailhead Gear Rentals test suites (Python and .NET) and report one result per suite.
#
# Usage: scripts/run-tests.sh [--python-only | --dotnet-only | --help]
#
#   --python-only   run only the Python tests (src/python)
#   --dotnet-only   run only the .NET tests (src/dotnet)
#   --help          show this text
#
# Environment: PYTHON  the Python interpreter to use (default: python3)
# Exit status: 0 every selected suite passed, 1 a suite failed, 2 wrong usage.
# The script only reads the repository and runs tests. It deletes nothing and needs no network access.
set -u

usage() {
  sed -n '2,11p' "$0" | sed 's/^# \{0,1\}//'
}

run_python=1
run_dotnet=1
case "${1:-}" in
  "") ;;
  --python-only) run_dotnet=0 ;;
  --dotnet-only) run_python=0 ;;
  --help|-h) usage; exit 0 ;;
  *) echo "Unknown option: $1" >&2; usage >&2; exit 2 ;;
esac
if [ "$#" -gt 1 ]; then
  echo "Too many arguments." >&2; usage >&2; exit 2
fi

# Find the repository root: the nearest parent folder of this script that contains src/python.
root="$(cd "$(dirname "$0")" && pwd)"
while [ "$root" != "/" ] && [ ! -d "$root/src/python" ]; do
  root="$(dirname "$root")"
done
if [ ! -d "$root/src/python" ]; then
  echo "Cannot find src/python above $0" >&2; exit 2
fi

status=0
if [ "$run_python" -eq 1 ]; then
  if (cd "$root/src/python" && "${PYTHON:-python3}" -m pytest -q); then
    echo "Python tests: PASS"
  else
    echo "Python tests: FAIL"; status=1
  fi
fi
if [ "$run_dotnet" -eq 1 ]; then
  if (cd "$root/src/dotnet" && dotnet test); then
    echo ".NET tests: PASS"
  else
    echo ".NET tests: FAIL"; status=1
  fi
fi
exit "$status"
