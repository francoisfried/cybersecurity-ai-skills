# Contributing

To suggest a correction, open an issue and name the skill, describe what was confusing, and give a fictional example of the result you expected. For sensitive concerns, follow [SECURITY.md](SECURITY.md).

Obtain francoisfried's approval before adding a skill. For an existing skill, edit its single canonical file at `skills/<discipline>/<name>/SKILL.md`. Follow the [Agent Skills specification](https://agentskills.io/specification). This collection uses two single-line metadata fields, name and description. Use the existing [template](TEMPLATE.md) for an approved addition. Register its name and discipline in the validator and link it in the catalog.

Use plain language and vendor-neutral instructions. Keep platform details in guides. Write examples entirely from invented inputs and show the expected decision and output. Try the case in a fresh conversation and record which assistant and setup method you tested in the pull request.

From the repository folder, run the following with Python 3.9 or later.

```sh
python3 check.py --build
python3 check.py
```

Commit the generated ZIPs alongside source changes. Update the changelog and affected guides. GitHub Actions runs the same validation on pushes and pull requests.
