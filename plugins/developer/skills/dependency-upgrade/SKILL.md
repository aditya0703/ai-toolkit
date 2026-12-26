---
name: dependency-upgrade
description: Use when upgrading a library, framework, runtime or base image, handling a security advisory, or working through a pile of outdated packages. Reads the real changes, upgrades in small steps and proves nothing broke.
license: MIT
metadata:
  source: original
---

# Dependency upgrade

The version number is a promise. The changelog is a claim. Your tests are the evidence.

## 1. Know why

| Reason | Approach |
|---|---|
| Security advisory | Is the vulnerable code reachable here? Smallest version that fixes it, now. |
| End of support | Plan it, with a date |
| Needed feature | Only that package |
| General upkeep | Patch and minor together, majors one at a time |

"It is outdated" is not a reason to take a major version this week.

## 2. Know where you stand

- Build and tests pass before you start. If not, fix that first.
- Read the lockfile for what is really installed, not the manifest range.
- List where it is used. Few uses may mean replacing or removing it is cheaper.
- Is the behavior you rely on tested? If not, add tests before upgrading.

## 3. Read the changes

From the installed version to the target, for every major in between: changelog, migration guide, and open issues that mention the target version. Write down only what touches your usage. Check the runtime, peer dependencies and license as well.

Use the official docs for that version. Do not rely on memory for API changes.

## 4. Take small steps

1. One package, or one family that must move together, per pull request.
2. Majors one at a time. Skip a major only if its guide says you can.
3. Upgrade, run the official codemod if there is one, then fix by hand.
4. Commit the version change and lockfile apart from your code changes.
5. Look at the lockfile diff: unexpected new packages, new install scripts, changed sources.

## 5. Prove it

- Types, lint, tests, build
- Deprecation warnings, old and new
- Behavior tests often miss: serialization, dates, defaults, timeouts, TLS, sorting, log format
- Size, start-up time and memory, if they matter
- Run the real app through its main path

## 6. Ship it so you can go back

Release it alone, not with a feature. Watch errors and latency. Note whether going back is possible after data has been written by the new version.

## If it fights back

After two failed attempts, stop. Report what breaks, why, and the options: a shim, a fork for a limited time, replacing the package, or staying put with the risk written down.

## Report

```
<package> <from> -> <to>, because <reason>
Affects us: <changes that matter> / Does not: <majors skipped over with no impact>
Checked: <commands and results>
Not checked:
Going back: <how, until when>
```
