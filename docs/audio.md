# Audio messages

<!-- agent-hint
covers: speak, audio queue, sounds, audio service, plugin queries
source: ovos_pydantic_models/audio/
generated: no
verify: python3 docs/check_examples.py
see: docs/ocp.md
-->

These messages ask for speech output, control audio playback and query audio plugins.

## Speech and sounds

| Class | Topic | Data to know |
|---|---|---|
| `SpeakMessage` | `speak` | `utterance` is required. `expect_response` asks the listener to record a reply. |
| `SpeakB64AudioMessage` | `speak:b64_audio` | Ask for synthesized audio without playback. |
| `SpeakB64AudioResponseMessage` | `speak:b64_audio.response` | `audio`, `listen`, `tts_id` and `utterance` are all required. |
| `MycroftAudioQueueMessage` | `mycroft.audio.queue` | Give `uri`, `binary_data` or `filename`. |
| `MycroftAudioPlaySoundMessage` | `mycroft.audio.play_sound` | Give `uri` or `binary_data`. |

```python
from ovos_pydantic_models import MycroftAudioQueueData, MycroftAudioQueueMessage

msg = MycroftAudioQueueMessage(
    data=MycroftAudioQueueData(uri="file:///tmp/tts_output.wav"))
```

`MycroftSpeechStopMessage` and `MycroftAudioSpeechStopMessage` have the same topic, `mycroft.audio.speech.stop`. The second class has a `skill_id` field in its data.

## Audio service

For each audio service command the package has a `mycroft.audio.service.*` class and an `ovos.audio.service.*` class. The two classes of a command have the same payload type.

| Command | Classes |
|---|---|
| Play | `AudioServicePlayMessage` is `mycroft.audio.service.play`, `OvosAudioServicePlayMessage` is `ovos.audio.service.play` |
| Stop | `AudioServiceStopMessage` is `mycroft.audio.service.stop`, `OvosAudioServiceStopMessage` is `ovos.audio.service.stop` |

The response classes of the queries exist only under the `mycroft` prefix.

```python
from ovos_pydantic_models import AudioServicePlayData, AudioServicePlayMessage

msg = AudioServicePlayMessage(
    data=AudioServicePlayData(tracks=["https://example.com/song.mp3"]))
```

The `track` field of `AudioPlayingTrackData` is free text. An audio backend reports a title or a URI.

## Video and web services

The modules `audio.video_service` and `audio.web_service` model the `ovos.video.service.*` and `ovos.web.service.*` topics. The catalog marks both modules as beta.

## Plugin queries

The module `audio.opm` has the queries for TTS, audio backend and G2P plugins. The listener queries are on the [Listener](listener.md) page.

---
[← OCP](ocp.md) · [Home](index.md) · [Listener →](listener.md)
