# ovos-pydantic-models

<!-- agent-hint
covers: what the package is, installation, one example, the page list
source: ovos_pydantic_models/, pyproject.toml
generated: no
verify: python3 docs/check_examples.py
see: docs/index.md
-->

Typed [Pydantic](https://docs.pydantic.dev/) v2 models for the messages on the [OVOS messagebus](https://github.com/OpenVoiceOS/ovos-messagebus). A skill, a plugin or a test can build a message with checked fields, or validate a message that it receives.

The models are beta and are not a stable API contract. They can differ from what a service puts on the bus. Check the producer before you depend on a model.

## Install

```bash
uv pip install --prerelease=allow ovos-pydantic-models
```

`--prerelease=allow` is necessary because the newest stable release does not have all the models that these pages describe. The OVOS-INTENT-4 registration models are one example.

The package depends only on Pydantic 2.

## Example

```python
from ovos_pydantic_models import SpeakData, SpeakMessage

msg = SpeakMessage(data=SpeakData(utterance="Hello, world!"))
print(msg.message_type)   # speak
print(msg.data.expect_response)   # False

# A frame from the bus uses the key "type"
frame = {"type": "speak", "data": {"utterance": "Hello"}, "context": {}}
speak = SpeakMessage.model_validate({
    "message_type": frame["type"],
    "data": frame["data"],
    "context": frame["context"],
})
print(speak.data.utterance)   # Hello
```

A model does not check the message type. Read [Use the models](docs/developer-guide.md) before you parse bus traffic.

## Documentation

| Page | What you get there |
|---|---|
| [Index](docs/index.md) | The pages in reading order |
| [Use the models](docs/developer-guide.md) | Build, send, receive and test messages |
| [All messages](docs/messages.md) | Each message type, its class and its data fields |
| [OVOS technical manual: core libraries](https://openvoiceos.github.io/beta-technical-manual/core-libraries/) | The place of this package among the OVOS core libraries |

A [browsable catalog](https://openvoiceos.github.io/ovos-pydantic-models/) of message classes is on GitHub Pages. `tools/generate_site.py` builds it.

## Related projects

- [ovos-messagebus](https://github.com/OpenVoiceOS/ovos-messagebus): the message bus service.
- [ovos-bus-client](https://github.com/OpenVoiceOS/ovos-bus-client): the client library for the bus.
- [ovos-audio](https://github.com/OpenVoiceOS/ovos-audio): the speech output and audio playback service.
- [ovos-dinkum-listener](https://github.com/OpenVoiceOS/ovos-dinkum-listener): the wake word and speech-to-text service.

## License

Apache 2.0. See [LICENSE](LICENSE).

---

## Credits

Developed by [TigreGótico](https://tigregotico.pt) for
[OpenVoiceOS](https://openvoiceos.org).

[![NGI0 Commons Fund](./ngi.png)](https://nlnet.nl/project/OpenVoiceOS)

This project was funded through the [NGI0 Commons Fund](https://nlnet.nl/commonsfund),
a fund established by [NLnet](https://nlnet.nl) with financial support from the
European Commission's [Next Generation Internet](https://ngi.eu) programme, under
the aegis of [DG Communications Networks, Content and Technology](https://commission.europa.eu/about-european-commission/departments-and-executive-agencies/communications-networks-content-and-technology_en)
under grant agreement No [101135429](https://cordis.europa.eu/project/id/101135429).
