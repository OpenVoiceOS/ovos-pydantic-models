# Intent pipeline messages

<!-- agent-hint
covers: utterance lifecycle, intent registration, converse, fallback, stop
source: ovos_pydantic_models/intents/
generated: no
verify: python3 docs/check_examples.py
see: docs/messages.md
-->

These messages take an utterance from its source to a skill handler. The package models two sets of topics, so choose the set that your services use.

## Two sets of topics

One set follows the [OVOS specifications](https://github.com/OpenVoiceOS/architecture). The other set holds the topics that are older than the specifications. A model for a topic does not show that a service uses the topic. Check the service.

| Step | Specification class | Older class |
|---|---|---|
| Utterance input | `OvosUtteranceHandleMessage`: `ovos.utterance.handle` | `RecognizerLoopUtteranceMessage`: `recognizer_loop:utterance` |
| No match | `OvosIntentUnmatchedMessage`: `ovos.intent.unmatched` | `CompleteIntentFailureMessage`: `complete_intent_failure` |
| Keyword intent | `OvosIntentRegisterKeywordMessage`: `ovos.intent.register.keyword` | `RegisterIntentMessage`: `register_intent` |
| Template intent | `OvosIntentRegisterTemplateMessage`: `ovos.intent.register.template` | `PadatiousRegisterIntentMessage`: `padatious:register_intent` |
| Converse poll | `OvosConversePingMessage`: `ovos.converse.ping` | `SkillConversePingMessage`: `{skill_id}.converse.ping` |
| Fallback poll | `OvosFallbackPingMessage`: `ovos.fallback.ping` | `OvosSkillsFallbackPingMessage`: `ovos.skills.fallback.ping` |

ovos-core and ovos-workshop run the fallback poll on `ovos.skills.fallback.ping` and `ovos.skills.fallback.pong`.

## Utterance lifecycle

| Class | Topic | Data to know |
|---|---|---|
| `OvosUtteranceHandleMessage` | `ovos.utterance.handle` | `utterances` is required. Send `lang` only when you know it. |
| `OvosIntentMatchedMessage` | `ovos.intent.matched` | `pipeline_id` and `slots` are required. |
| `OvosIntentHandlerStartMessage` | `ovos.intent.handler.start` | `skill_id`, `intent_name` |
| `OvosIntentHandlerCompleteMessage` | `ovos.intent.handler.complete` | `skill_id`, `intent_name` |
| `OvosIntentHandlerErrorMessage` | `ovos.intent.handler.error` | `exception` is also required. |
| `OvosUtteranceHandledMessage` | `ovos.utterance.handled` | free dictionary |

## Intent registration

The `ovos.intent.*` registration models follow OVOS-INTENT-4. A template registration needs at least one entry in `samples`. A vocabulary of a keyword intent also needs at least one entry.

```python
from ovos_pydantic_models import (
    OvosIntentRegisterKeywordData,
    OvosIntentRegisterKeywordMessage,
    VocabularyDescriptor,
)

msg = OvosIntentRegisterKeywordMessage(data=OvosIntentRegisterKeywordData(
    skill_id="lighting.skill",
    intent_name="set_brightness",
    lang="en-US",
    required=[VocabularyDescriptor(name="set", samples=["set", "change"])],
))
print(msg.message_type)   # ovos.intent.register.keyword
```

The older Adapt and Padatious models are in the modules `intents.adapt` and `intents.padatious`. Import them from the module:

```python
from ovos_pydantic_models.intents.padatious import (
    PadatiousRegisterIntentData,
    PadatiousRegisterIntentMessage,
)

msg = PadatiousRegisterIntentMessage(data=PadatiousRegisterIntentData(
    name="my-skill:Hello", lang="en-US", samples=["hello"]))
```

The Padatious data has no skill ID field.

## Converse

| Class | Topic | Data to know |
|---|---|---|
| `OvosConversePongMessage` | `ovos.converse.pong` | `result` claims the utterance. `error_code` gives a reason to decline. |
| `SkillConversePongMessage` | `skill.converse.pong` | `can_handle` |
| `SkillConverseRequestMessage` | `{skill_id}.converse.request` | `skill_id`, `utterances`, `lang` |
| `SkillConverseResponseMessage` | `skill.converse.response` | `result`, `error` |

The module `intents.converse` also has the activation, deactivation and `get_response` messages.

## Fallback

| Class | Topic | Data to know |
|---|---|---|
| `OvosSkillsFallbackRegisterMessage` | `ovos.skills.fallback.register` | `priority` has the default 101. |
| `OvosSkillsFallbackPongMessage` | `ovos.skills.fallback.pong` | `can_handle` |
| `OvosFallbackPongMessage` | `ovos.fallback.pong` | `skill_id`, `can_handle` and `utterance` are required. |
| `OvosSkillsFallbackRequestMessage` | `ovos.skills.fallback.{skill_id}.request` | `skill_id`, `utterances`, `lang` |

## Stop

| Class | Topic | Data to know |
|---|---|---|
| `StopGlobalMessage` | `stop:global` | free dictionary |
| `StopSkillMessage` | `stop:skill` | `skill_id` |
| `MycroftStopMessage` | `mycroft.stop` | free dictionary |
| `SkillStopPingMessage` | `{skill_id}.stop.ping` | `skill_id` |
| `SkillStopPongMessage` | `skill.stop.pong` | `skill_id`, `can_handle` |
| `SkillStopRequestMessage` | `{skill_id}.stop` | free dictionary |
| `MycroftStopHandledMessage` | `mycroft.stop.handled` | `by` |

---
[← Base models and session](message-base.md) · [Home](index.md) · [OCP →](ocp.md)
