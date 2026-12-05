# Chapter 15 exercise — Write the content exclusion list for Trailhead Gear Rentals

**Exam objectives:** D6.1, D2.3, D6.4 · **Time:** about 20 minutes · **Needs Copilot:** no (the check runs offline)

## Scenario
Trailhead Gear Rentals (fictional) is about to add three kinds of sensitive content to this repository:

1. a `secrets/` folder at the repository root (API keys for the fictional payment provider),
2. `.env` files that can appear in any folder,
3. private key files that end in `.pem`, in any folder.

The team also decided that the shared pricing contract in `contract/` must not inform Copilot.
Everything else must stay available to Copilot. If you exclude too much, Copilot loses useful context.

## Task
Edit `exercises/ch15/my-exclusions.yml`. Write the list a repository administrator would paste into
**Repository > Settings > Copilot > Content exclusion**. Use the documented repository-level syntax:

```yaml
- "/PATH/TO/DIRECTORY/OR/FILE"
```

Rules of the syntax (from the official page linked below):

- one path per line, quoted, after `- `;
- a leading `/` anchors the path at the repository root;
- a name without `/` matches a file of that name anywhere;
- fnmatch patterns such as `*` and `**` are allowed; matching is case insensitive;
- comment lines start with `#`.

## Check your work
```bash
# from course_repo/ (macOS and Linux)
EXCLUSIONS_FILE=exercises/ch15/my-exclusions.yml python -m pytest -q solutions/ch15
```
```powershell
# Windows PowerShell
$env:EXCLUSIONS_FILE = "exercises/ch15/my-exclusions.yml"; python -m pytest -q solutions/ch15
```
The check confirms the format and tests your list against sample paths: paths that must be excluded and
paths that must stay available.

**Limit of the check:** `solutions/ch15/check_exclusions.py` is a small teaching approximation of path matching.
It is not GitHub's matcher. The only real test is the one in the lab: paste the list into an organization-owned
repository, reload the editor, and open an excluded file.

## Hints
- Compare `/secrets/**` with `secrets`: which one covers files below the folder?
- `.env` without a slash matches the file name in every folder.
- Do not exclude `/src/**`. The test fails if `src/python/trailhead/pricing.py` is excluded.

Reference: <https://docs.github.com/en/copilot/how-tos/configure-content-exclusion/exclude-content-from-copilot>
