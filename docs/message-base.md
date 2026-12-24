# Base models and session

<!-- agent-hint
covers: OpenVoiceOSMessage, MessageContext, Session and its parts
source: ovos_pydantic_models/message.py, ovos_pydantic_models/session.py
generated: partly, the field tables, by python3 docs/check_examples.py --write
verify: python3 docs/check_examples.py
see: docs/developer-guide.md
-->

Each message has a topic, a payload and a context. This page gives the fields of these models and of the session.

## OpenVoiceOSMessage

The base class of all messages. The field `message_type` has the alias `type`, the key that a bus frame uses. The base class reads both names.

<!-- generated: fields OpenVoiceOSMessage -->
| Field | Type | Default | Description |
|---|---|---|---|
| `message_type` | `str` | required | The type of the message (e.g., 'speak', 'recognizer_loop:utterance'). |
| `data` | `MessageData` | `{}` | The payload data of the message. |
| `context` | `MessageContext` | `MessageContext()` | Contextual information about the message. |
<!-- end generated -->

```python
from ovos_pydantic_models import OpenVoiceOSMessage

msg = OpenVoiceOSMessage.model_validate({"type": "my.custom.event", "data": {"x": 1}})
frame = msg.model_dump(by_alias=True)   # the key is "type"
```

A subclass does not keep the alias. Read [The type key of a frame](developer-guide.md#the-type-key-of-a-frame).

## MessageContext

The routing context of a message. It keeps keys that it does not declare.

<!-- generated: fields MessageContext -->
| Field | Type | Default | Description |
|---|---|---|---|
| `source` | `MessageSource` | `None` | Origin of the message (e.g., 'skills', 'listener', 'audio'). |
| `destination` | `MessageDestination` | `None` | Intended recipient(s) of the message. None is considered a broadcast |
| `session` | `Optional[Session]` | `None` | Session-specific context. |
<!-- end generated -->

## Session

The state of one conversation, in `context.session`. It drops keys that it does not declare.

<!-- generated: fields Session -->
| Field | Type | Default | Description |
|---|---|---|---|
| `session_id` | `str` | `'default'` | Unique identifier for the session. |
| `expiration_seconds` | `int` | `-1` | Time-to-live for the session in seconds (-1 for no expiration). |
| `active_skills` | `List[Tuple[str, float]]` | `[]` | List of active skills in the session, each with its last activation timestamp (skill_id, timestamp). |
| `utterance_states` | `Dict[str, UtteranceState]` | `{}` | Dictionary mapping skill IDs to their current utterance state (INTENT or RESPONSE). |
| `lang` | `str` | `'en-us'` | Language of the session (e.g., 'en-us'). |
| `context` | `IntentContextManager` | `IntentContextManager()` | Context manager for the session's conversational flow. |
| `site_id` | `str` | `'unknown'` | Identifier for the physical location or device. |
| `pipeline` | `Optional[List[str]]` | `None` | Ordered list of pipeline matcher references. Absent when the producer declared none. |
| `location` | `Dict[str, Any]` | `{}` | Location the session resolves place-dependent answers against. |
| `system_unit` | `str` | `'metric'` | Preferred system of measurement ('metric' or 'imperial'). |
| `time_format` | `str` | `'full'` | Preferred time format ('full' or '12hour'/'24hour'). |
| `date_format` | `str` | `'DMY'` | Preferred date format ('DMY', 'MDY', 'YMD'). |
| `is_speaking` | `bool` | `False` | True if the device is currently speaking. |
| `is_recording` | `bool` | `False` | True if the device is currently recording audio. |
| `blacklisted_intents` | `List[str]` | `[]` | List of intent names that are blacklisted for this session. |
| `blacklisted_skills` | `List[str]` | `[]` | List of skill IDs that are blacklisted for this session. |
| `touch_time` | `int` | `int(time.time())` | Timestamp of the last interaction with the session. |
| `secondary_langs` | `Optional[List[str]]` | `None` | Additional BCP-47 tags the session also understands. |
| `output_lang` | `Optional[str]` | `None` | BCP-47 tag the response is rendered in. |
| `stt_lang` | `Optional[str]` | `None` | BCP-47 tag the transcriber reported for the current utterance. |
| `request_lang` | `Optional[str]` | `None` | BCP-47 tag the client requested for the current utterance. |
| `detected_lang` | `Optional[str]` | `None` | BCP-47 tag a detector inferred for the current utterance. |
| `intent_context` | `Optional[Dict[str, Any]]` | `None` | Conversational context entries keyed by context name. |
| `active_handlers` | `Optional[List[SessionHandler]]` | `None` | Skills holding an activation slot, most recent first. |
| `converse_handlers` | `Optional[List[SessionHandler]]` | `None` | Skills eligible for the converse poll. |
| `response_mode` | `Optional[ResponseMode]` | `None` | The skill awaiting a raw utterance, if any. |
| `fallback_handlers` | `Optional[List[str]]` | `None` | Skill IDs registered as fallback handlers. |
| `persona_id` | `Optional[str]` | `None` | Persona the session routes conversational queries to. |
| `blacklisted_pipelines` | `Optional[List[str]]` | `None` | Pipeline matcher references barred from this session. |
| `audio_transformers` | `Optional[List[str]]` | `None` | Audio transformer plugins active in this session. |
| `utterance_transformers` | `Optional[List[str]]` | `None` | Utterance transformer plugins active in this session. |
| `metadata_transformers` | `Optional[List[str]]` | `None` | Metadata transformer plugins active in this session. |
| `intent_transformers` | `Optional[List[str]]` | `None` | Intent transformer plugins active in this session. |
| `dialog_transformers` | `Optional[List[str]]` | `None` | Dialog transformer plugins active in this session. |
| `tts_transformers` | `Optional[List[str]]` | `None` | TTS transformer plugins active in this session. |
| `blacklisted_audio_transformers` | `Optional[List[str]]` | `None` | Audio transformers barred from this session. |
| `blacklisted_utterance_transformers` | `Optional[List[str]]` | `None` | Utterance transformers barred from this session. |
| `blacklisted_metadata_transformers` | `Optional[List[str]]` | `None` | Metadata transformers barred from this session. |
| `blacklisted_intent_transformers` | `Optional[List[str]]` | `None` | Intent transformers barred from this session. |
| `blacklisted_dialog_transformers` | `Optional[List[str]]` | `None` | Dialog transformers barred from this session. |
| `blacklisted_tts_transformers` | `Optional[List[str]]` | `None` | TTS transformers barred from this session. |
<!-- end generated -->

`utterance_states` accepts the strings `"intent"` and `"response"` and converts them to `UtteranceState`.

```python
from ovos_pydantic_models import MessageContext, Session, UtteranceState

session = Session(session_id="user-abc", lang="de-de",
                  utterance_states={"skill-weather.example": UtteranceState.RESPONSE})
context = MessageContext(source="skills", session=session)
```

## Intent context

`Session.context` holds a stack of frames with their timestamps. A frame keeps keys that it does not declare.

### IntentContextManager

<!-- generated: fields IntentContextManager -->
| Field | Type | Default | Description |
|---|---|---|---|
| `timeout` | `int` | `120` | Time-to-live (in seconds) for context frames. |
| `frame_stack` | `List[Tuple[IntentContextManagerFrame, float]]` | `[]` | Stack of context frames, each paired with a timestamp of its creation/last update. |
| `context_keywords` | `List[str]` | `[]` | Keywords used for context management. |
| `context_max_frames` | `int` | `3` | Maximum number of context frames to retain. |
| `context_greedy` | `bool` | `False` | If true, all entities update context; otherwise, only keywords. |
<!-- end generated -->

### IntentContextManagerFrame

<!-- generated: fields IntentContextManagerFrame -->
| Field | Type | Default | Description |
|---|---|---|---|
| `entities` | `List[ContextEntity]` | `[]` | List of entities belonging to this frame. |
| `metadata` | `Dict[str, Any]` | `{}` | Arbitrary metadata describing the context frame. |
<!-- end generated -->

### ContextEntity

<!-- generated: fields ContextEntity -->
| Field | Type | Default | Description |
|---|---|---|---|
| `data` | `str` | required | The entity tag (e.g., 'time'). |
| `key` | `str` | required | The proper name of the entity (e.g., '10:00 AM'). |
| `confidence` | `float` | `1.0` | Confidence score for the entity. |
| `origin` | `Optional[str]` | `None` | Origin of the entity, used for context depth calculation. |
<!-- end generated -->

## Session handlers

`Session.active_handlers` and `Session.converse_handlers` hold `SessionHandler` entries. `Session.response_mode` holds one `ResponseMode`.

### SessionHandler

<!-- generated: fields SessionHandler -->
| Field | Type | Default | Description |
|---|---|---|---|
| `skill_id` | `str` | required | ID of the skill holding the slot. |
| `activated_at` | `float` | required | Unix timestamp of the activation. |
<!-- end generated -->

### ResponseMode

<!-- generated: fields ResponseMode -->
| Field | Type | Default | Description |
|---|---|---|---|
| `skill_id` | `str` | required | ID of the skill awaiting the response. |
| `expires_at` | `float` | required | Unix timestamp after which the hold is void. |
<!-- end generated -->

---
[← Use the models](developer-guide.md) · [Home](index.md) · [Intent pipeline →](intent-pipeline.md)
