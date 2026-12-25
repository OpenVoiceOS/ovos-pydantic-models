# OCP messages

<!-- agent-hint
covers: media entries, OCP enums, names that collide, seek
source: ovos_pydantic_models/skills/ocp.py, ovos_pydantic_models/skills/game.py, ovos_pydantic_models/audio/ocp.py
generated: partly, the field tables, by python3 docs/check_examples.py --write
verify: python3 docs/check_examples.py
see: docs/messages.md
-->

OCP (OVOS Common Play) is the media playback protocol. This page shows the media models and where they differ from the values on the bus.

## Difference from `ovos_utils.ocp`

`ovos_utils.ocp` defines `PlayerState`, `MediaType`, `PlaybackType`, `LoopState` and `TrackState` as integer enums. The enums with these names in this package are string enums. ovos-workshop uses the enums of `ovos_utils.ocp`, so a model can reject a value from the bus:

- `OvosCommonPlayPlayerStateMessage` rejects the numeric `state` that ovos-workshop sends.
- `OvosCommonPlayQueryMessage` rejects a numeric `question_type`.
- `MediaEntry.match_confidence` accepts only the six values of `MatchConfidence`, from 0.0 to 1.0. `ovos_utils.ocp` uses a number from 0 to 100.
- `PluginStream` requires `uri`, `plugin_id` and `stream_id`. The class with this name in `ovos_utils.ocp` has `stream` and `extractor_id`.

`OvosCommonPlayStatusResponseData` takes the integer values. Its `media_state` is an `OcpMediaState`.

The `results` list of a query response also accepts a plain dictionary. Check the type of each item before you read its attributes.

## Two names to import with care

| Top-level name | What you get |
|---|---|
| `MediaState` | `OcpMediaState`, the integer enum of the audio layer |
| `OcpPlaybackState` | The string enum `MediaState` of `skills.ocp` |
| `OvosCommonPlaySkillPlayMessage` | The game message `ovos.common_play.skill.play` |
| `OvosCommonPlaySkillPlayRequestMessage` | The dynamic message `ovos.common_play.{skill_id}.play` |

## Build a query response

```python
from ovos_pydantic_models import (
    MediaEntry,
    OvosCommonPlayQueryResponseData,
    OvosCommonPlayQueryResponseMessage,
    PlaybackType,
)

entry = MediaEntry(uri="https://example.com/song.mp3", title="My Song",
                   playback=PlaybackType.AUDIO)
msg = OvosCommonPlayQueryResponseMessage(data=OvosCommonPlayQueryResponseData(
    phrase="my song", skill_id="my-skill", skill_name="My Skill",
    thumbnail="", results=[entry], searching=False,
))
```

## Seek

`OvosCommonPlaySeekData` needs `seekValue` or `seconds`. `seekValue` is an absolute position in milliseconds. `seconds` is a signed offset from the current position.

```python
from ovos_pydantic_models import OvosCommonPlaySeekData, OvosCommonPlaySeekMessage

back = OvosCommonPlaySeekMessage(data=OvosCommonPlaySeekData(seconds=-10))
```

## Media models

### BaseMediaEntry

`MediaEntry` has these fields. `PluginStream` adds `plugin_id` and `stream_id`. Both keep other keys.

<!-- generated: fields BaseMediaEntry -->
| Field | Type | Default | Description |
|---|---|---|---|
| `uri` | `str` | required | The URI of the media. |
| `title` | `Optional[str]` | `None` |  |
| `artist` | `Optional[str]` | `None` |  |
| `album` | `Optional[str]` | `None` |  |
| `image` | `Optional[str]` | `None` |  |
| `playback` | `PlaybackType` | `PlaybackType.AUDIO` |  |
| `match_confidence` | `MatchConfidence` | `MatchConfidence.AVERAGE` |  |
| `media_type` | `MediaType` | `MediaType.GENERIC` |  |
| `skill_id` | `Optional[str]` | `None` |  |
| `length` | `Optional[int]` | `None` |  |
| `position` | `Optional[int]` | `None` |  |
| `bg_image` | `Optional[str]` | `None` |  |
<!-- end generated -->

### Playlist

<!-- generated: fields Playlist -->
| Field | Type | Default | Description |
|---|---|---|---|
| `title` | `Optional[str]` | `None` |  |
| `author` | `Optional[str]` | `None` |  |
| `image` | `Optional[str]` | `None` |  |
| `thumbnail` | `Optional[str]` | `None` |  |
| `url` | `Optional[str]` | `None` |  |
| `entries` | `List[MediaEntry]` | `[]` |  |
<!-- end generated -->

---
[← Intent pipeline](intent-pipeline.md) · [Home](index.md) · [Audio →](audio.md)
