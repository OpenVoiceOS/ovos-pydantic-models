# Listener messages

<!-- agent-hint
covers: utterance, wake words, listener state, microphone, topics without a model
source: ovos_pydantic_models/listener/
generated: no
verify: python3 docs/check_examples.py
see: docs/intent-pipeline.md
-->

These messages carry the speech-to-text result, the wake word events and the listener state.

## Utterance

`RecognizerLoopUtteranceData` requires `utterances` and `lang`. It keeps other keys.

```python
from ovos_pydantic_models import RecognizerLoopUtteranceData, RecognizerLoopUtteranceMessage

msg = RecognizerLoopUtteranceMessage(data=RecognizerLoopUtteranceData(
    utterances=["play some jazz"], lang="en-us"))
print(msg.message_type)   # recognizer_loop:utterance
```

## Wake words

`RecognizerLoopWakeWordMessage`, `RecognizerLoopHotwordMessage`, `RecognizerLoopStopwordMessage` and `RecognizerLoopWakeupWordMessage` use `RecognizerLoopWakeWordData`. It requires `key_phrase`, `engine`, `time`, `sessionId`, `accountId` and `model`.

## Listener state

| Class | Topic |
|---|---|
| `RecognizerLoopStateSetMessage` | `recognizer_loop:state.set` |
| `RecognizerLoopStateGetMessage` | `recognizer_loop:state.get` |
| `RecognizerLoopStateResponseMessage` | `recognizer_loop:state.get.response` |

```python
from ovos_pydantic_models import (
    ListeningState,
    RecognizerLoopStateSetData,
    RecognizerLoopStateSetMessage,
)

sleep = RecognizerLoopStateSetMessage(
    data=RecognizerLoopStateSetData(state=ListeningState.SLEEPING))
```

The [enum table](messages.md#enums) gives all the values of `ListeningState`.

## Plugin queries

The module `listener.opm` has the queries for STT, wake word, VAD and microphone plugins.

## Topics without a model

The package has no model for these topics of the OVOS-AUDIO-IN-1 specification: `ovos.listener.wakeword`, `ovos.listener.record.started`, `ovos.listener.record.ended`, `ovos.listener.sleep`, `ovos.listener.wake`, `ovos.listener.awoken`, `ovos.mic.listen` and `ovos.stt.failed`. [Issue 49](https://github.com/OpenVoiceOS/ovos-pydantic-models/issues/49) tracks them. To validate such a message, use `OpenVoiceOSMessage`, and check the payload yourself.

---
[← Audio](audio.md) · [Home](index.md) · [Skill manager →](skill-manager.md)
