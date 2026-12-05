# Chapter 15 — what was checked, and how

Checked on 2026-12-04, macOS, Python 3.15.2, pytest 9.2.0.

## Reference solution (offline format and sample-path check)
Command, from `course_repo/`:
```
python -m pytest -q -p no:cacheprovider solutions/ch15
```
Last lines of the real output:
```
...............                                                          [100%]
15 passed in 0.04s
```
The same test also passed (15 passed) against the teaching file
`EXCLUSIONS_FILE=docs/admin/content-exclusion-repository.yml`.

## Starter file (expected to fail until you add paths)
Command: `EXCLUSIONS_FILE=exercises/ch15/my-exclusions.yml python -m pytest -q -p no:cacheprovider solutions/ch15`
Result: `8 failed, 7 passed`, which is the intended starting state.

## Example files in `docs/admin/`
- `content-exclusion-repository.yml` and `content-exclusion-organization.yml` parse as YAML (PyYAML `safe_load`).
- `editor-settings.jsonc` parses as JSON after the `//` comment lines are removed.
- The language identifiers used (`python`, `csharp`, `markdown`, `yaml`, `plaintext`, `dotenv`) are listed on
  <https://code.visualstudio.com/docs/languages/identifiers> (read 2026-12-04).

## Not verified here (needs the product and organization rights)
- **No exclusion rule was applied to a real repository or organization.** `check_exclusions.py` is a teaching
  approximation of path matching; GitHub's matcher is the authority.
- The behaviour in the editor (no inline suggestion in an excluded file, the status icon, the chat test with
  `explain this file`, the reload after up to 30 minutes) is described from the official documentation and must be
  recorded by an organization owner for the video.
- The editor settings were not loaded into VS Code here.
