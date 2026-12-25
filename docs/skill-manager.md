# Skill manager messages

<!-- agent-hint
covers: skill lifecycle, handler events, detach, installer, settings, session sync, scheduler, configuration
source: ovos_pydantic_models/core/, ovos_pydantic_models/skills/__init__.py
generated: no
verify: python3 docs/check_examples.py
see: docs/messages.md
-->

These messages manage skills, their settings, package installation, the default session and the configuration.

## Skill lifecycle

The module `core.skill_manager` has the readiness, list, activation and training messages. A `skillmanager.activate` request accepts a skill ID or `"all"`.

```python
from ovos_pydantic_models import SkillManagerActivateData, SkillManagerActivateMessage

msg = SkillManagerActivateMessage(data=SkillManagerActivateData(skill="all"))
```

## Two classes with one name

The top-level import gives the class of `core.skill_manager` for these names.

| Name | Top-level class | Other class |
|---|---|---|
| `DetachIntentData` | requires `skill_id` | `intents.adapt` requires `intent_name` |
| `MycroftSkillHandlerStartData` | requires `name` | `skills` requires `handler` and `skill_id` |

The Adapt pipeline plugin reads `intent_name` from a `detach_intent` message. For that message, import from `intents.adapt`:

```python
from ovos_pydantic_models.intents.adapt import DetachIntentData, DetachIntentMessage

msg = DetachIntentMessage(data=DetachIntentData(intent_name="my-skill:Hello"))
```

## Package installer

| Class | Topic | Data to know |
|---|---|---|
| `OvosSkillsInstallMessage` | `ovos.skills.install` | `url` |
| `OvosSkillsUninstallMessage` | `ovos.skills.uninstall` | `skill_id` or `package_name` |
| `OvosPipInstallMessage` | `ovos.pip.install` | `packages` |
| `OvosPipUninstallMessage` | `ovos.pip.uninstall` | `packages` |

Each request has a `.complete` and a `.failed` message. The `error` field of a failure is an `InstallError`. A failed skill removal also accepts a free string.

```python
from ovos_pydantic_models import OvosPipInstallData, OvosPipInstallMessage

msg = OvosPipInstallMessage(data=OvosPipInstallData(packages=["requests"]))
```

## Skill settings

| Class | Topic |
|---|---|
| `SkillSettingsChangeMessage` | `skill.settings.change` |
| `SkillSettingsUpdatedMessage` | `skill.settings.updated` |
| `OvosSkillsSettingsChangedMessage` | `ovos.skills.settings_changed` |
| `MycroftSkillsSettingsChangedMessage` | `mycroft.skills.settings.changed` |

## Session, scheduler and configuration

- `OvosSessionUpdateDefaultData` is a subclass of `Session`, so the whole session is the payload of `ovos.session.update_default`.
- The module `core.scheduler` has the `mycroft.scheduler.*` messages. It also has `SchedulerUpdateEventLegacyMessage` for `mycroft.schedule.update_event`.
- The module `core.configuration` has the configuration patch, language output and IP location messages.

---
[← Listener](listener.md) · [Home](index.md) · [All messages →](messages.md)
