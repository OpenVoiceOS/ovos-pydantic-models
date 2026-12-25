# ovos-pydantic-models

Pydantic v2 models for OVOS messagebus messages. The package is a library. It depends only on `pydantic` and has no entry point.

## Map

| Path | Content |
|---|---|
| `ovos_pydantic_models/message.py` | `OpenVoiceOSMessage` and `MessageContext`, the base of all messages |
| `ovos_pydantic_models/session.py` | `Session`, intent context and session handlers |
| `ovos_pydantic_models/__init__.py` | The top-level exports. Not every class is in it. |
| `ovos_pydantic_models/audio/`, `listener/` | Speech output, audio playback, listener and plugin queries |
| `ovos_pydantic_models/intents/` | Utterance lifecycle, registration, converse, fallback, stop |
| `ovos_pydantic_models/skills/` | OCP, common query, game, persona and alert messages |
| `ovos_pydantic_models/core/` | Skill manager, installer, settings, session sync, scheduler, configuration |
| `ovos_pydantic_models/gui/`, `phal/` | GUI and platform messages |
| `test/unittests/` | Unit tests |
| `tools/generate_site.py` | Builds the message catalog from the classes |
| `tools/scan_for_messages.py` | Finds message types in a workspace of OVOS clones |
| `docs/` | The documentation. `docs/check_examples.py` checks it. |

## Commands

The test workflow is `.github/workflows/unit_tests.yml`. It installs the `dev` extra and runs the tests in `test/`.

```bash
uv pip install --prerelease=allow --python .venv/bin/python -e ".[dev]"
.venv/bin/pytest test/
python3 docs/check_examples.py            # compare the docs with the source
python3 docs/check_examples.py --write    # rewrite the generated tables
```

`.github/workflows/docs_site.yml` builds the catalog with `python tools/generate_site.py site` and deploys it to GitHub Pages.

Other workflows: `conventional-label.yaml`, `license_tests.yml`, `pipaudit.yml`, `repo_health.yml`, `release_preview.yml`, `release_workflow.yml`, `publish_stable.yml`.

## Rules

- After a change to a class, a field or a topic, run `python3 docs/check_examples.py --write`. No workflow runs this script.
- Tests in `test/unittests/` assert topics and payload shapes, so such a change can fail `unit_tests.yml`.
- Some tests skip without `ovos-bus-client`, `ovos-core` and `ovos-utils`. The `dev` extra installs them.
- The release workflow writes `ovos_pydantic_models/version.py`. Do not edit that file.

## Traps

- Only `OpenVoiceOSMessage` reads the frame key `type`. A subclass that declares `message_type` again has no alias.
- A class name can exist in two modules. Read `docs/messages.md` before you add an export.
- `tools/generate_site.py` skips each `__init__` module and each repeated class name, so the catalog does not have those classes.
- The enums in `skills/ocp.py` are strings, except `MatchConfidence`, which holds floats from 0.0 to 1.0. `ovos_utils.ocp` uses integers for the enums with the same names.
