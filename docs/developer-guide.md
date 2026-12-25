# Use the models

<!-- agent-hint
covers: construction, bus-client bridge, received frames, dynamic types, limits of validation
source: ovos_pydantic_models/message.py, ovos_pydantic_models/intents/converse.py, test/unittests/test_message_base.py
generated: no
verify: python3 docs/check_examples.py
see: docs/message-base.md
-->

This page shows how to build a message, send it, validate a received message and test your code.

## Build a message

Each message has a class. Many classes also have a data class for the payload.

```python
from ovos_pydantic_models import SpeakData, SpeakMessage

msg = SpeakMessage(data=SpeakData(utterance="It is 3 pm."))
print(msg.message_type)   # speak
payload = msg.model_dump(mode="json", exclude_none=True)
```

`payload` has the keys `message_type`, `data` and `context`. `exclude_none=True` leaves out the fields that have no value.

## Send and receive with ovos-bus-client

`ovos-bus-client` is not a dependency of this package. Install it with `uv pip install ovos-bus-client`. These two functions convert between its `Message` and a model.

```python
from ovos_bus_client.message import Message
from ovos_pydantic_models import OpenVoiceOSMessage

def to_bus(msg: OpenVoiceOSMessage) -> Message:
    frame = msg.model_dump(mode="json", exclude_none=True)
    return Message(frame["message_type"], frame.get("data", {}), frame["context"])

def from_bus(message: Message, model: type[OpenVoiceOSMessage]) -> OpenVoiceOSMessage:
    return model.model_validate({
        "message_type": message.msg_type,
        "data": message.data,
        "context": message.context,
    })
```

In a skill or a plugin, `self.bus.emit(to_bus(msg))` sends the message. In a bus handler, `from_bus(message, SpeakMessage)` gives a typed object.

## The `type` key of a frame

A frame on the bus names its topic with the key `type`. Only the base class `OpenVoiceOSMessage` reads that key and writes it with `model_dump(by_alias=True)`. Each subclass declares `message_type` again, without the alias. Thus:

- A subclass with a fixed topic ignores the key `type`. It keeps its default topic.
- A subclass with a dynamic topic rejects a frame that has only the key `type`.

Give the subclass the key `message_type`, as `from_bus` does.

## Topics that contain a skill ID

Some topics contain a skill ID or an intent name. The class has no default for `message_type`, so you supply it.

```python
from ovos_pydantic_models import SkillConversePingData, SkillConversePingMessage

msg = SkillConversePingMessage(
    message_type="my-skill.converse.ping",
    data=SkillConversePingData(skill_id="my-skill", utterances=["hello"], lang="en-us"),
)
```

[All messages](messages.md) marks these classes with `(dynamic)`.

## What validation checks

Validation checks that each required field is present. It checks that Pydantic can convert the value of each declared field to the field type. Some models also limit a number to a range, need at least one entry in a list, or need one field of a group. For example, `OvosCommonPlaySeekData` needs `seekValue` or `seconds`. A failed check raises `ValidationError`.

```python
from pydantic import ValidationError
from ovos_pydantic_models import RecognizerLoopUtteranceData

try:
    RecognizerLoopUtteranceData(lang="en-us")
except ValidationError as error:
    print(error.errors()[0]["loc"])   # ('utterances',)
```

Validation does not check these things:

- **The topic.** `message_type` is a plain string. A class accepts a topic that is not its own. Compare `msg.message_type` yourself.
- **Unknown keys.** Most data classes ignore a key that they do not declare. `SpeakData` drops a `lang` key, and it drops a misspelled optional field, without an error. [All messages](messages.md) shows the classes that keep other keys.
- **The session.** `Session` drops unknown keys. It also fills each missing field with its default. A round trip through a model can thus change the session of a message.

## One class name, two modules

Some class names exist in two modules with different fields. The top-level import gives only one of them. Read [Shared names](messages.md#shared-names) before you import such a class.

## Use in tests

Validate each message that your code puts on the bus. This finds a missing field or a wrong type. Use `from_bus` on the captured message, then assert the values.

In this example, `from_bus` is the function from [Send and receive with ovos-bus-client](#send-and-receive-with-ovos-bus-client).

```python
from ovos_bus_client.message import Message
from ovos_pydantic_models import SpeakMessage

def assert_speak(message: Message, text: str) -> None:
    assert message.msg_type == "speak"
    speak = from_bus(message, SpeakMessage)
    assert speak.data.utterance == text
```

---
[← Index](index.md) · [Home](index.md) · [Base models and session →](message-base.md)
