# ovos-pydantic-models documentation

<!-- agent-hint
covers: the pages in reading order
source: ovos_pydantic_models/
generated: no
verify: python3 docs/check_examples.py
see: README.md
-->

Build and validate OVOS messagebus messages with Pydantic models. The [README](../README.md) tells you how to install the package.

| Page | What you get there |
|---|---|
| [Use the models](developer-guide.md) | Build, send, receive and test messages, and what validation does not check |
| [Base models and session](message-base.md) | The fields of the message, the context and the session |
| [Intent pipeline](intent-pipeline.md) | Utterance, intent registration, converse, fallback and stop messages |
| [OCP](ocp.md) | Media entries, player messages and the difference from `ovos_utils.ocp` |
| [Audio](audio.md) | Speech output, the audio service and plugin queries |
| [Listener](listener.md) | Utterances, wake words, microphone and listener state |
| [Skill manager](skill-manager.md) | Skill lifecycle, settings, installer, session sync and configuration |
| [All messages](messages.md) | Each message type, class, data field and enum, from the source |
