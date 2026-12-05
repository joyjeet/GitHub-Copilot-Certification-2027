# Chapter 7 exercise: verification record

Recorded 2026-12-04 on macOS with Python 3.15.2 and pytest 9.2.0, from the `course_repo` folder.

## Reference solution
Command:
```
TRAILHEAD_TARGET=solution python -m pytest -q -p no:cacheprovider exercises/ch07
```
Last lines of the real output:
```
........                                                                 [100%]
8 passed in 0.02s
```

## Untouched starter (expected to fail until the learner does the exercise)
Command:
```
python -m pytest -q -p no:cacheprovider exercises/ch07
```
Last line of the real output:
```
2 failed, 6 passed in 0.04s
```

## Not verified here
The tests check only the form of the customization files: location, frontmatter keys and glob patterns. Whether
GitHub Copilot Chat, Copilot code review or Copilot cloud agent reads and follows these files needs the product and a
repository on GitHub, and was not run in this environment. The frontmatter keys were checked on 2026-12-04 against:
- https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-repository-instructions (`applyTo`, `excludeAgent`)
- https://code.visualstudio.com/docs/agent-customization/prompt-files (`name`, `description`, `argument-hint`, `agent`, `model`, `tools`)
