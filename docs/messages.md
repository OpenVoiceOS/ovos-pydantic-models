# All messages

<!-- agent-hint
covers: every message class, shared names, enums and catalog marks
source: ovos_pydantic_models/, tools/generate_site.py
generated: yes, by python3 docs/check_examples.py --write
verify: python3 docs/check_examples.py
see: docs/developer-guide.md
-->

This page lists each message class, each enum and each name that occurs twice. `docs/check_examples.py` writes the tables from the source.

## How to read the tables

- **Message type** is the topic on the bus. `(dynamic)` shows that you supply the topic when you build the message.
- **Required data** and **Optional data** are the fields of `data`. `free dictionary` shows that the model does not check the keys.
- The tables do not show a rule that needs one field of a group. `mycroft.audio.queue` needs `uri`, `filename` or `binary_data`. `mycroft.audio.play_sound` needs `uri` or `binary_data`. `ovos.common_play.seek` needs `seekValue` or `seconds`.
- `other keys` shows that the data model keeps keys that it does not declare.
- **Top level** shows whether `from ovos_pydantic_models import <Class>` gives this class.

## Catalog marks

`tools/generate_site.py` puts these marks on modules in the browsable catalog. It also marks a class when the class docstring says that it is deprecated, beta or legacy.

<!-- generated: status -->
| Mark | Modules |
|---|---|
| Deprecated | `gui.homescreen`, `gui.media_player`, `gui.notifications`, `gui.widgets`, `phal.configuration_provider`, `phal.wifi_setup` |
| Beta | `audio.video_service`, `audio.web_service`, `gui.namespace` |
| Legacy | `audio.audioservice`, `intents.adapt`, `intents.padatious` |
<!-- end generated -->

## Messages by module

<!-- generated: messages -->
### `audio.audioservice`

| Message type | Class | Required data | Optional data | Top level |
|---|---|---|---|---|
| `mycroft.audio.service.play` | `AudioServicePlayMessage` | `tracks` | `repeat`, `utterance` | yes |
| `mycroft.audio.service.queue` | `AudioServiceQueueMessage` | `tracks` | - | yes |
| `mycroft.audio.service.pause` | `AudioServicePauseMessage` | - | free dictionary | yes |
| `mycroft.audio.service.resume` | `AudioServiceResumeMessage` | - | free dictionary | yes |
| `mycroft.audio.service.next` | `AudioServiceNextMessage` | - | free dictionary | yes |
| `mycroft.audio.service.prev` | `AudioServicePrevMessage` | - | free dictionary | yes |
| `mycroft.audio.service.stop` | `AudioServiceStopMessage` | - | free dictionary | yes |
| `mycroft.audio.playing_track` | `AudioPlayingTrackMessage` | `track` | - | yes |
| `mycroft.audio.queue_end` | `AudioQueueEndMessage` | - | free dictionary | yes |
| `mycroft.audio.service.track_info` | `AudioServiceTrackInfoMessage` | - | free dictionary | no |
| `mycroft.audio.service.track_info_reply` | `AudioServiceTrackInfoReplyMessage` | - | other keys | yes |
| `mycroft.audio.service.list_backends` | `AudioServiceListBackendsMessage` | - | free dictionary | yes |
| `mycroft.audio.service.list_backends.response` | `AudioServiceListBackendsResponseMessage` | `backends` | other keys | yes |
| `mycroft.audio.service.get_track_length` | `AudioServiceGetTrackLengthMessage` | - | free dictionary | yes |
| `mycroft.audio.service.get_track_length.response` | `AudioServiceGetTrackLengthResponseMessage` | - | `length` | yes |
| `mycroft.audio.service.get_track_position` | `AudioServiceGetTrackPositionMessage` | - | free dictionary | yes |
| `mycroft.audio.service.get_track_position.response` | `AudioServiceGetTrackPositionResponseMessage` | - | `position` | yes |
| `mycroft.audio.service.set_track_position` | `AudioServiceSetTrackPositionMessage` | `position` | - | yes |
| `mycroft.audio.service.seek_forward` | `AudioServiceSeekForwardMessage` | - | `seconds` | yes |
| `mycroft.audio.service.seek_backward` | `AudioServiceSeekBackwardMessage` | - | `seconds` | yes |
| `ovos.audio.service.play` | `OvosAudioServicePlayMessage` | `tracks` | `repeat`, `utterance` | yes |
| `ovos.audio.service.queue` | `OvosAudioServiceQueueMessage` | `tracks` | - | yes |
| `ovos.audio.service.pause` | `OvosAudioServicePauseMessage` | - | free dictionary | yes |
| `ovos.audio.service.resume` | `OvosAudioServiceResumeMessage` | - | free dictionary | yes |
| `ovos.audio.service.next` | `OvosAudioServiceNextMessage` | - | free dictionary | yes |
| `ovos.audio.service.prev` | `OvosAudioServicePrevMessage` | - | free dictionary | yes |
| `ovos.audio.service.stop` | `OvosAudioServiceStopMessage` | - | free dictionary | yes |
| `ovos.audio.service.seek_forward` | `OvosAudioServiceSeekForwardMessage` | - | `seconds` | yes |
| `ovos.audio.service.seek_backward` | `OvosAudioServiceSeekBackwardMessage` | - | `seconds` | yes |
| `ovos.audio.service.set_track_position` | `OvosAudioServiceSetTrackPositionMessage` | `position` | - | yes |
| `ovos.audio.service.get_track_length` | `OvosAudioServiceGetTrackLengthMessage` | - | free dictionary | yes |
| `ovos.audio.service.get_track_position` | `OvosAudioServiceGetTrackPositionMessage` | - | free dictionary | yes |
| `ovos.audio.service.track_info` | `OvosAudioServiceTrackInfoMessage` | - | free dictionary | yes |
| `ovos.audio.service.list_backends` | `OvosAudioServiceListBackendsMessage` | - | free dictionary | yes |
| `ovos.audio.playing_track` | `OvosAudioPlayingTrackMessage` | - | free dictionary | no |
| `ovos.audio.queue_end` | `OvosAudioQueueEndMessage` | - | free dictionary | no |
| `ovos.stop` | `OvosStopMessage` | - | free dictionary | no |

### `audio.ocp`

| Message type | Class | Required data | Optional data | Top level |
|---|---|---|---|---|
| `ovos.common_play.media.state` | `OvosCommonPlayMediaStateMessage` | `state` | - | yes |
| `ovos.common_play.cork` | `OvosCommonPlayCorkMessage` | - | free dictionary | yes |
| `ovos.common_play.duck` | `OvosCommonPlayDuckMessage` | - | free dictionary | yes |
| `ovos.common_play.uncork` | `OvosCommonPlayUncorkMessage` | - | free dictionary | yes |
| `ovos.common_play.unduck` | `OvosCommonPlayUnduckMessage` | - | free dictionary | yes |

### `audio.opm`

| Message type | Class | Required data | Optional data | Top level |
|---|---|---|---|---|
| `ovos.languages.tts` | `OvosLanguagesTtsMessage` | - | free dictionary | yes |
| `ovos.languages.tts.response` | `OvosLanguagesTtsResponseMessage` | `langs` | - | yes |
| `opm.tts.query` | `OpmTtsQueryMessage` | - | free dictionary | yes |
| `opm.tts.query.response` | `OpmTtsQueryResponseMessage` | `plugins`, `langs`, `configs`, `options` | - | yes |
| `opm.audio.query` | `OpmAudioQueryMessage` | - | free dictionary | yes |
| `opm.audio.query.response` | `OpmAudioQueryResponseMessage` | `plugins`, `configs`, `options` | - | yes |
| `opm.g2p.query` | `OpmG2pQueryMessage` | - | free dictionary | yes |
| `opm.g2p.query.response` | `OpmG2pQueryResponseMessage` | `plugins`, `langs`, `configs`, `options` | - | yes |

### `audio.playback`

| Message type | Class | Required data | Optional data | Top level |
|---|---|---|---|---|
| `mycroft.audio.speech.stop` | `MycroftSpeechStopMessage` | - | free dictionary | yes |
| `mycroft.audio.speak.status` | `MycroftAudioSpeakStatusMessage` | - | free dictionary | yes |
| `mycroft.audio.is_speaking` | `MycroftAudioIsSpeakingMessage` | `speaking` | - | yes |
| `mycroft.audio.queue` | `MycroftAudioQueueMessage` | - | `uri`, `filename`, `binary_data`, `audio_ext`, `viseme`, `listen` | yes |
| `mycroft.audio.play_sound` | `MycroftAudioPlaySoundMessage` | - | `uri`, `binary_data`, `audio_ext`, `force_unmute` | yes |
| `mycroft.audio.play_sound.response` | `MycroftAudioPlaySoundResponseMessage` | - | free dictionary | yes |
| `speak` | `SpeakMessage` | `utterance` | `expect_response`, `meta` | yes |
| `speak:b64_audio` | `SpeakB64AudioMessage` | `utterance` | `listen` | yes |
| `speak:b64_audio.response` | `SpeakB64AudioResponseMessage` | `audio`, `listen`, `tts_id`, `utterance` | - | yes |

### `audio.recognizer_loop`

| Message type | Class | Required data | Optional data | Top level |
|---|---|---|---|---|
| `recognizer_loop:audio_output_start` | `RecognizerLoopAudioOutputStartMessage` | - | free dictionary | yes |
| `recognizer_loop:audio_output_end` | `RecognizerLoopAudioOutputEndMessage` | - | free dictionary | yes |

### `audio.video_service`

| Message type | Class | Required data | Optional data | Top level |
|---|---|---|---|---|
| `ovos.video.service.play` | `OvosVideoServicePlayMessage` | `tracks` | `repeat`, `utterance` | yes |
| `ovos.video.service.stop` | `OvosVideoServiceStopMessage` | - | free dictionary | yes |
| `ovos.video.service.pause` | `OvosVideoServicePauseMessage` | - | free dictionary | yes |
| `ovos.video.service.resume` | `OvosVideoServiceResumeMessage` | - | free dictionary | yes |
| `ovos.video.service.next` | `OvosVideoServiceNextMessage` | - | free dictionary | yes |
| `ovos.video.service.prev` | `OvosVideoServicePrevMessage` | - | free dictionary | yes |
| `ovos.video.service.seek_forward` | `OvosVideoServiceSeekForwardMessage` | - | `seconds` | yes |
| `ovos.video.service.seek_backward` | `OvosVideoServiceSeekBackwardMessage` | - | `seconds` | yes |
| `ovos.video.service.set_track_position` | `OvosVideoServiceSetTrackPositionMessage` | `position` | - | yes |
| `ovos.video.service.get_track_position` | `OvosVideoServiceGetTrackPositionMessage` | - | free dictionary | yes |
| `ovos.video.service.get_track_length` | `OvosVideoServiceGetTrackLengthMessage` | - | free dictionary | yes |
| `ovos.video.service.track_info` | `OvosVideoServiceTrackInfoMessage` | - | free dictionary | yes |
| `ovos.video.service.list_backends` | `OvosVideoServiceListBackendsMessage` | - | free dictionary | yes |

### `audio.web_service`

| Message type | Class | Required data | Optional data | Top level |
|---|---|---|---|---|
| `ovos.web.service.play` | `OvosWebServicePlayMessage` | `tracks` | `repeat`, `utterance` | yes |
| `ovos.web.service.stop` | `OvosWebServiceStopMessage` | - | free dictionary | yes |
| `ovos.web.service.pause` | `OvosWebServicePauseMessage` | - | free dictionary | yes |
| `ovos.web.service.resume` | `OvosWebServiceResumeMessage` | - | free dictionary | yes |
| `ovos.web.service.next` | `OvosWebServiceNextMessage` | - | free dictionary | yes |
| `ovos.web.service.prev` | `OvosWebServicePrevMessage` | - | free dictionary | yes |
| `ovos.web.service.seek_forward` | `OvosWebServiceSeekForwardMessage` | - | `seconds` | yes |
| `ovos.web.service.seek_backward` | `OvosWebServiceSeekBackwardMessage` | - | `seconds` | yes |
| `ovos.web.service.set_track_position` | `OvosWebServiceSetTrackPositionMessage` | `position` | - | yes |
| `ovos.web.service.get_track_position` | `OvosWebServiceGetTrackPositionMessage` | - | free dictionary | yes |
| `ovos.web.service.get_track_length` | `OvosWebServiceGetTrackLengthMessage` | - | free dictionary | yes |
| `ovos.web.service.track_info` | `OvosWebServiceTrackInfoMessage` | - | free dictionary | yes |
| `ovos.web.service.list_backends` | `OvosWebServiceListBackendsMessage` | - | free dictionary | yes |

### `core.configuration`

| Message type | Class | Required data | Optional data | Top level |
|---|---|---|---|---|
| `configuration.patch` | `ConfigurationPatchMessage` | `config` | - | yes |
| `configuration.updated` | `ConfigurationUpdatedMessage` | - | free dictionary | yes |
| `configuration.patch.clear` | `ConfigurationPatchClearMessage` | - | free dictionary | yes |
| `configuration.cache.clear` | `ConfigurationCacheClearMessage` | - | free dictionary | yes |
| `ovos.language.output.force` | `OvosLanguageOutputForceMessage` | `lang` | - | yes |
| `ovos.language.output.reset` | `OvosLanguageOutputResetMessage` | - | free dictionary | yes |
| `ovos.ipgeo.update` | `OvosIpGeoUpdateMessage` | `location` | - | yes |

### `core.scheduler`

| Message type | Class | Required data | Optional data | Top level |
|---|---|---|---|---|
| `mycroft.scheduler.schedule_event` | `SchedulerScheduleEventMessage` | `event`, `time` | `repeat`, `data` | yes |
| `mycroft.scheduler.remove_event` | `SchedulerRemoveEventMessage` | `event` | - | yes |
| `mycroft.scheduler.update_event` | `SchedulerUpdateEventMessage` | `event` | `data` | yes |
| `mycroft.scheduler.get_event` | `SchedulerGetEventMessage` | `name` | - | yes |
| `mycroft.scheduler.list_events` | `SchedulerListEventsMessage` | - | free dictionary | yes |
| `mycroft.schedule.update_event` | `SchedulerUpdateEventLegacyMessage` | - | free dictionary | no |

### `core.session`

| Message type | Class | Required data | Optional data | Top level |
|---|---|---|---|---|
| `ovos.session.sync` | `OvosSessionSyncMessage` | - | free dictionary | yes |
| `ovos.session.update_default` | `OvosSessionUpdateDefaultMessage` | - | `session_id`, `expiration_seconds`, `active_skills`, `utterance_states`, `lang`, `context`, `site_id`, `pipeline`, `location`, `system_unit`, `time_format`, `date_format`, `is_speaking`, `is_recording`, `blacklisted_intents`, `blacklisted_skills`, `touch_time`, `secondary_langs`, `output_lang`, `stt_lang`, `request_lang`, `detected_lang`, `intent_context`, `active_handlers`, `converse_handlers`, `response_mode`, `fallback_handlers`, `persona_id`, `blacklisted_pipelines`, `audio_transformers`, `utterance_transformers`, `metadata_transformers`, `intent_transformers`, `dialog_transformers`, `tts_transformers`, `blacklisted_audio_transformers`, `blacklisted_utterance_transformers`, `blacklisted_metadata_transformers`, `blacklisted_intent_transformers`, `blacklisted_dialog_transformers`, `blacklisted_tts_transformers` | yes |

### `core.skill_installer`

| Message type | Class | Required data | Optional data | Top level |
|---|---|---|---|---|
| `ovos.skills.install` | `OvosSkillsInstallMessage` | `url` | - | yes |
| `ovos.skills.install.failed` | `OvosSkillsInstallFailedMessage` | `error` | - | yes |
| `ovos.skills.install.complete` | `OvosSkillsInstallCompleteMessage` | - | free dictionary | yes |
| `ovos.skills.uninstall` | `OvosSkillsUninstallMessage` | - | `skill_id`, `package_name`, other keys | yes |
| `ovos.skills.uninstall.failed` | `OvosSkillsUninstallFailedMessage` | `error` | - | yes |
| `ovos.skills.uninstall.complete` | `OvosSkillsUninstallCompleteMessage` | - | free dictionary | yes |
| `ovos.pip.install` | `OvosPipInstallMessage` | `packages` | - | yes |
| `ovos.pip.install.failed` | `OvosPipInstallFailedMessage` | `error` | - | yes |
| `ovos.pip.install.complete` | `OvosPipInstallCompleteMessage` | - | free dictionary | yes |
| `ovos.pip.uninstall` | `OvosPipUninstallMessage` | `packages` | - | yes |
| `ovos.pip.uninstall.failed` | `OvosPipUninstallFailedMessage` | `error` | - | yes |
| `ovos.pip.uninstall.complete` | `OvosPipUninstallCompleteMessage` | - | free dictionary | yes |

### `core.skill_manager`

| Message type | Class | Required data | Optional data | Top level |
|---|---|---|---|---|
| `mycroft.ready` | `MycroftReadyMessage` | - | free dictionary | yes |
| `mycroft.skills.is_ready` | `MycroftSkillsIsReadyMessage` | - | free dictionary | yes |
| `mycroft.skills.is_ready.response` | `MycroftSkillsIsReadyResponseMessage` | `status` | - | yes |
| `mycroft.skills.ready` | `MycroftSkillsReadyMessage` | - | free dictionary | yes |
| `mycroft.skills.activate` | `MycroftSkillsActivateMessage` | `skill_id` | other keys | yes |
| `mycroft.skills.deactivate` | `MycroftSkillsDeactivateMessage` | `skill_id` | other keys | yes |
| `skillmanager.list` | `SkillManagerListMessage` | - | free dictionary | yes |
| `mycroft.skills.list` | `MycroftSkillsListMessage` | - | other keys | yes |
| `skillmanager.deactivate` | `SkillManagerDeactivateMessage` | `skill` | - | yes |
| `skillmanager.deactivate.response` | `SkillManagerDeactivateResponseMessage` | - | free dictionary | yes |
| `skillmanager.keep` | `SkillManagerKeepMessage` | `skill` | - | yes |
| `skillmanager.keep.response` | `SkillManagerKeepResponseMessage` | - | free dictionary | yes |
| `skillmanager.activate` | `SkillManagerActivateMessage` | `skill` | - | yes |
| `skillmanager.activate.response` | `SkillManagerActivateResponseMessage` | - | free dictionary | yes |
| `mycroft.skills.error` | `MycroftSkillsErrorMessage` | `internet_loaded`, `network_loaded` | `error` | yes |
| `mycroft.skills.initialized` | `MycroftSkillsInitializedMessage` | - | free dictionary | yes |
| `mycroft.skills.train` | `MycroftSkillsTrainMessage` | - | free dictionary | yes |
| `mycroft.skills.trained` | `MycroftSkillsTrainedMessage` | - | `error` | yes |
| `mycroft.skill.enable_intent` | `MycroftSkillEnableIntentMessage` | `intent_name` | - | yes |
| `mycroft.skill.disable_intent` | `MycroftSkillDisableIntentMessage` | `intent_name` | - | yes |
| `mycroft.skill.set_cross_context` | `MycroftSkillSetCrossContextMessage` | `context`, `word`, `origin` | - | yes |
| `mycroft.skill.remove_cross_context` | `MycroftSkillRemoveCrossContextMessage` | `context` | - | yes |
| `mycroft.skill.handler.start` | `MycroftSkillHandlerStartMessage` | `name` | - | yes |
| `mycroft.skill.handler.complete` | `MycroftSkillHandlerCompleteMessage` | `name` | - | yes |
| `mycroft.skills.shutdown` | `MycroftSkillsShutdownMessage` | `id`, `folder` | - | yes |
| `mycroft.skills.loading_failure` | `MycroftSkillsLoadingFailureMessage` | `id`, `folder` | - | yes |
| `mycroft.skills.settings.changed` | `MycroftSkillsSettingsChangedMessage` | `skill_id` | - | yes |
| `detach_skill` | `DetachSkillMessage` | `skill_id` | - | yes |
| `detach_intent` | `DetachIntentMessage` | `skill_id` | - | yes |
| `mycroft.skill.loaded` | `MycroftSkillLoadedMessage` | - | free dictionary | no |

### `core.skill_settings`

| Message type | Class | Required data | Optional data | Top level |
|---|---|---|---|---|
| `skill.settings.change` | `SkillSettingsChangeMessage` | `skill_id` | `settings`, other keys | yes |
| `skill.settings.updated` | `SkillSettingsUpdatedMessage` | `skill_id` | `settings`, other keys | yes |
| `ovos.skills.settings_changed` | `OvosSkillsSettingsChangedMessage` | `skill_id` | - | yes |

### `gui`

| Message type | Class | Required data | Optional data | Top level |
|---|---|---|---|---|
| `mycroft.gui.available` | `MycroftGuiAvailableMessage` | - | `permanent` | no |
| `mycroft.gui.unavailable` | `MycroftGuiUnavailableMessage` | - | free dictionary | no |

### `gui.homescreen`

| Message type | Class | Required data | Optional data | Top level |
|---|---|---|---|---|
| `homescreen.manager.add` | `HomescreenManagerAddMessage` | `id` | other keys | yes |
| `homescreen.manager.remove` | `HomescreenManagerRemoveMessage` | `id` | - | yes |
| `homescreen.manager.list` | `HomescreenManagerListMessage` | - | free dictionary | yes |
| `homescreen.manager.list.response` | `HomescreenManagerListResponseMessage` | `homescreens` | - | yes |
| `homescreen.manager.get_active` | `HomescreenManagerGetActiveMessage` | - | free dictionary | yes |
| `homescreen.manager.get_active.response` | `HomescreenManagerGetActiveResponseMessage` | - | `homescreen` | yes |
| `homescreen.manager.set_active` | `HomescreenManagerSetActiveMessage` | `id` | - | yes |
| `homescreen.manager.disable_active` | `HomescreenManagerDisableActiveMessage` | - | free dictionary | yes |
| `homescreen.manager.show_active` | `HomescreenManagerShowActiveMessage` | - | free dictionary | yes |
| `homescreen.manager.reload.list` | `HomescreenManagerReloadListMessage` | - | free dictionary | yes |
| `homescreen.manager.activate.display` | `HomescreenManagerActivateDisplayMessage` | `homescreen_id` | - | yes |
| `homescreen.register.examples` | `HomescreenRegisterExamplesMessage` | `skill_id`, `utterances`, `lang` | - | yes |
| `homescreen.manager.app` | `HomescreenManagerAppMessage` | `skill_id`, `name` | `icon`, other keys | yes |
| `homescreen.register.app` | `HomescreenRegisterAppMessage` | `skill_id`, `name` | `icon`, other keys | yes |
| `homescreen.wallpaper.set` | `HomescreenWallpaperSetMessage` | `wallpaper` | - | yes |
| `homescreen.metadata.get` | `HomescreenMetadataGetMessage` | - | free dictionary | yes |
| `mycroft.device.show.idle` | `MycroftDeviceShowIdleMessage` | - | free dictionary | yes |
| `mycroft.device.settings` | `MycroftDeviceSettingsMessage` | - | free dictionary | yes |
| `mycroft.mark2.register_idle` | `MycroftMark2RegisterIdleMessage` | `name`, `id` | - | yes |
| `mycroft.mark2.reset_idle` | `MycroftMark2ResetIdleMessage` | `id` | - | yes |
| `mycroft.mark2.collect_idle` | `MycroftMark2CollectIdleMessage` | - | free dictionary | yes |
| `ovos.homescreen.displayed` | `OvosHomescreenDisplayedMessage` | - | free dictionary | yes |
| `ovos.homescreen.main_view.current_index.set` | `OvosHomescreenMainViewCurrentIndexSetMessage` | `index` | - | yes |
| `homescreen.data.apps` | `HomescreenDataAppsMessage` | - | free dictionary | no |
| `homescreen.data.connectivity` | `HomescreenDataConnectivityMessage` | - | free dictionary | no |
| `homescreen.data.examples` | `HomescreenDataExamplesMessage` | - | free dictionary | no |
| `homescreen.data.notifications` | `HomescreenDataNotificationsMessage` | - | free dictionary | no |
| `homescreen.data.time` | `HomescreenDataTimeMessage` | - | free dictionary | no |
| `homescreen.data.wallpaper` | `HomescreenDataWallpaperMessage` | - | free dictionary | no |
| `homescreen.data.weather` | `HomescreenDataWeatherMessage` | - | free dictionary | no |
| `homescreen.widget.alarm` | `HomescreenWidgetAlarmMessage` | - | free dictionary | no |
| `homescreen.widget.media` | `HomescreenWidgetMediaMessage` | - | free dictionary | no |
| `homescreen.widget.timer` | `HomescreenWidgetTimerMessage` | - | free dictionary | no |
| `mycroft.gui.port` | `MycroftGuiPortMessage` | - | free dictionary | no |

### `gui.media_player`

| Message type | Class | Required data | Optional data | Top level |
|---|---|---|---|---|
| `gui.player.media.service.play` | `GuiPlayerMediaPlayMessage` | `track` | `mime_type` | yes |
| `gui.player.media.service.pause` | `GuiPlayerMediaPauseMessage` | - | free dictionary | yes |
| `gui.player.media.service.resume` | `GuiPlayerMediaResumeMessage` | - | free dictionary | yes |
| `gui.player.media.service.stop` | `GuiPlayerMediaStopMessage` | - | free dictionary | yes |
| `gui.player.media.service.set.meta` | `GuiPlayerMediaSetMetaMessage` | - | `title`, `image`, `artist` | yes |
| `gui.player.media.service.get.meta` | `GuiPlayerMediaGetMetaMessage` | - | free dictionary | yes |
| `gui.player.media.service.sync.status` | `GuiPlayerMediaSyncStatusMessage` | `status` | - | yes |
| `gui.player.media.service.current.media.status` | `GuiPlayerMediaCurrentStatusMessage` | `status` | - | yes |
| `gui.player.media.service.get.next` | `GuiPlayerMediaGetNextMessage` | - | free dictionary | yes |
| `gui.player.media.service.get.previous` | `GuiPlayerMediaGetPreviousMessage` | - | free dictionary | yes |
| `gui.player.media.service.get.repeat` | `GuiPlayerMediaGetRepeatMessage` | - | free dictionary | yes |
| `gui.player.media.service.get.shuffle` | `GuiPlayerMediaGetShuffleMessage` | - | free dictionary | yes |

### `gui.namespace`

| Message type | Class | Required data | Optional data | Top level |
|---|---|---|---|---|
| `gui.page.show` | `GuiPageShowMessage` | - | free dictionary | yes |
| `gui.page.delete` | `GuiPageDeleteMessage` | - | free dictionary | yes |
| `gui.page.delete.all` | `GuiPageDeleteAllMessage` | - | free dictionary | yes |
| `gui.value.set` | `GuiValueSetMessage` | - | free dictionary | yes |
| `gui.event.send` | `GuiEventSendMessage` | - | free dictionary | yes |
| `gui.clear.namespace` | `GuiClearNamespaceMessage` | - | free dictionary | yes |
| `gui.namespace.displayed` | `GuiNamespaceDisplayedMessage` | `skill_id` | - | yes |
| `gui.namespace.removed` | `GuiNamespaceRemovedMessage` | `skill_id` | - | yes |
| `gui.page_gained_focus` | `GuiPageGainedFocusMessage` | `skill_id`, `page_index` | - | yes |
| `gui.page_interaction` | `GuiPageInteractionMessage` | `skill_id`, `page_index` | - | yes |
| `gui.status.request` | `GuiStatusRequestMessage` | - | free dictionary | yes |
| `mycroft.gui.screen.close` | `MycroftGuiScreenCloseMessage` | `skill_id` | - | no |
| `mycroft.gui.connected` | `MycroftGuiConnectedMessage` | `gui_id` | - | no |

### `gui.notifications`

| Message type | Class | Required data | Optional data | Top level |
|---|---|---|---|---|
| `ovos.notification.api.set` | `OvosNotificationApiSetMessage` | `notification` | - | yes |
| `ovos.notification.api.set.controlled` | `OvosNotificationApiSetControlledMessage` | `notification` | - | yes |
| `ovos.notification.api.remove.controlled` | `OvosNotificationApiRemoveControlledMessage` | `notification` | - | yes |
| `ovos.notification.api.request.storage.model` | `OvosNotificationApiRequestStorageModelMessage` | - | free dictionary | yes |
| `ovos.notification.api.storage.clear` | `OvosNotificationApiStorageClearMessage` | - | free dictionary | yes |
| `ovos.notification.api.storage.clear.item` | `OvosNotificationApiStorageClearItemMessage` | `notification` | - | yes |
| `ovos.notification.api.pop.clear` | `OvosNotificationApiPopClearMessage` | - | free dictionary | yes |
| `ovos.notification.api.pop.clear.delete` | `OvosNotificationApiPopClearDeleteMessage` | - | free dictionary | yes |
| `ovos.notification.update_counter` | `OvosNotificationUpdateCounterMessage` | `count` | - | yes |
| `ovos.notification.update_storage_model` | `OvosNotificationUpdateStorageModelMessage` | - | `model` | yes |
| `ovos.notification.controlled.type.show` | `OvosNotificationControlledTypeShowMessage` | `type` | - | yes |
| `ovos.notification.controlled.type.remove` | `OvosNotificationControlledTypeRemoveMessage` | `type` | - | yes |
| `ovos.notification.show` | `OvosNotificationShowMessage` | `notification` | - | yes |
| `ovos.notification.notification_data` | `OvosNotificationDataMessage` | - | free dictionary | yes |

### `gui.shell`

| Message type | Class | Required data | Optional data | Top level |
|---|---|---|---|---|
| `ovos.shell.exec.factory.reset` | `OvosShellExecFactoryResetMessage` | `script` | - | no |
| `ovos.shell.gui.color.scheme.generate` | `OvosShellGuiColorSchemeGenerateMessage` | `primaryColor`, `secondaryColor`, `textColor` | - | no |
| `ovos.shell.gui.color.scheme.generated` | `OvosShellGuiColorSchemeGeneratedMessage` | `theme_name`, `theme_path` | - | no |
| `ovos.theme.get` | `OvosThemeGetMessage` | - | free dictionary | no |
| `smartspeaker.extension.extend.about` | `SmartSpeakerExtendAboutMessage` | `display_list` | - | no |

### `gui.widgets`

| Message type | Class | Required data | Optional data | Top level |
|---|---|---|---|---|
| `ovos.widgets.display` | `OvosWidgetsDisplayMessage` | `type` | `data` | yes |
| `ovos.widgets.remove` | `OvosWidgetsRemoveMessage` | `type` | - | yes |
| `ovos.widgets.update` | `OvosWidgetsUpdateMessage` | `type` | `data` | yes |
| `ovos.widgets.timer.display` | `OvosWidgetsTimerDisplayMessage` | `timer` | - | yes |
| `ovos.widgets.timer.update` | `OvosWidgetsTimerUpdateMessage` | `timer` | - | yes |
| `ovos.widgets.timer.remove` | `OvosWidgetsTimerRemoveMessage` | `timer_id` | - | yes |
| `ovos.widgets.alarm.display` | `OvosWidgetsAlarmDisplayMessage` | `alarm` | - | yes |
| `ovos.widgets.alarm.update` | `OvosWidgetsAlarmUpdateMessage` | `alarm` | - | yes |
| `ovos.widgets.alarm.remove` | `OvosWidgetsAlarmRemoveMessage` | `alarm_id` | - | yes |
| `ovos.widgets.media.display` | `OvosWidgetsMediaDisplayMessage` | `media` | - | yes |
| `ovos.widgets.media.update` | `OvosWidgetsMediaUpdateMessage` | `media` | - | yes |
| `ovos.widgets.media.remove` | `OvosWidgetsMediaRemoveMessage` | - | free dictionary | yes |

### `intents`

| Message type | Class | Required data | Optional data | Top level |
|---|---|---|---|---|
| `mycroft.intents.is_ready` | `MycroftIntentsIsReadyMessage` | - | free dictionary | no |
| `mycroft.intents.is_ready.response` | `MycroftIntentsIsReadyResponseMessage` | `status` | - | no |

### `intents.adapt`

| Message type | Class | Required data | Optional data | Top level |
|---|---|---|---|---|
| `register_vocab` | `RegisterVocabMessage` | - | `entity_value`, `entity_type`, `alias_of`, `regex`, `lang` | no |
| `register_intent` | `RegisterIntentMessage` | `name` | `requires`, `at_least_one`, `optional`, `excludes`, `requires_context`, `excludes_context` | no |
| `detach_intent` | `DetachIntentMessage` | `intent_name` | - | no |
| `detach_skill` | `DetachSkillMessage` | `skill_id` | - | no |
| `intent.service.adapt.get` | `IntentServiceAdaptGetMessage` | `utterance` | `lang` | no |
| `intent.service.adapt.reply` | `IntentServiceAdaptReplyMessage` | - | `intent` | no |
| `intent.service.adapt.manifest.get` | `IntentServiceAdaptManifestGetMessage` | - | free dictionary | no |
| `intent.service.adapt.manifest` | `IntentServiceAdaptManifestMessage` | - | `intents` | no |
| `intent.service.adapt.vocab.manifest.get` | `IntentServiceAdaptVocabManifestGetMessage` | - | free dictionary | no |
| `intent.service.adapt.vocab.manifest` | `IntentServiceAdaptVocabManifestMessage` | - | `vocab` | no |

### `intents.converse`

| Message type | Class | Required data | Optional data | Top level |
|---|---|---|---|---|
| `intent.service.skills.activate` | `IntentServiceSkillsActivateMessage` | `skill_id` | `timeout`, other keys | yes |
| `intent.service.skills.activated` | `IntentServiceSkillsActivatedMessage` | `skill_id` | - | yes |
| `intent.service.active_skills.get` | `IntentServiceActiveSkillsGetMessage` | - | free dictionary | yes |
| `intent.service.active_skills.reply` | `IntentServiceActiveSkillsReplyMessage` | `skills` | - | yes |
| `skill.converse.get_response.enable` | `SkillConverseGetResponseEnableMessage` | `skill_id` | - | yes |
| `skill.converse.get_response.disable` | `SkillConverseGetResponseDisableMessage` | `skill_id` | - | yes |
| `converse:skill` | `ConverseSkillMessage` | `skill_id`, `utterances`, `lang` | other keys | yes |
| `{skill_id}.converse.request` (dynamic) | `SkillConverseRequestMessage` | `skill_id`, `utterances`, `lang` | other keys | yes |
| `intent.service.skills.deactivate` | `IntentServiceSkillsDeactivateMessage` | `skill_id` | other keys | yes |
| `intent.service.skills.deactivated` | `IntentServiceSkillsDeactivatedMessage` | `skill_id` | - | yes |
| `skill.converse.pong` | `SkillConversePongMessage` | `skill_id` | `can_handle`, other keys | yes |
| `{skill_id}.converse.ping` (dynamic) | `SkillConversePingMessage` | `skill_id`, `utterances`, `lang` | other keys | yes |
| `skill.converse.response` | `SkillConverseResponseMessage` | `skill_id`, `result` | `error`, other keys | yes |
| `{skill_id}.converse.killed` (dynamic) | `SkillConverseKilledMessage` | `error` | other keys | yes |
| `{skill_id}.converse:{intent_name}` (dynamic) | `ConversationalIntentMessage` | - | other keys | yes |
| `ovos.converse.ping` | `OvosConversePingMessage` | `utterances`, `lang` | other keys | yes |
| `ovos.converse.pong` | `OvosConversePongMessage` | `skill_id`, `result` | `error_code`, other keys | yes |

### `intents.core`

| Message type | Class | Required data | Optional data | Top level |
|---|---|---|---|---|
| `intent.service.pipelines.reload` | `IntentServicePipelinesReloadMessage` | - | free dictionary | yes |
| `ovos.utterance.cancelled` | `OvosUtteranceCancelledMessage` | - | free dictionary | yes |
| `ovos.utterance.handled` | `OvosUtteranceHandledMessage` | - | free dictionary | yes |
| `complete_intent_failure` | `CompleteIntentFailureMessage` | `utterance`, `lang` | other keys | yes |
| `add_context` | `AddContextMessage` | `context` | `word`, `origin` | yes |
| `remove_context` | `RemoveContextMessage` | `context` | - | yes |
| `clear_context` | `ClearContextMessage` | - | free dictionary | yes |
| `intent.service.intent.get` | `IntentServiceIntentGetMessage` | `utterance` | `lang` | yes |
| `intent.service.intent.reply` | `IntentServiceIntentReplyMessage` | `utterance` | `intent` | yes |
| `{skill_id}.activate` (dynamic) | `SkillActivateMessage` | - | other keys | yes |
| `{skill_id}.deactivate` (dynamic) | `SkillDeactivateMessage` | - | other keys | yes |
| `ovos.utterance.speak` | `OvosUtteranceSpeakMessage` | - | free dictionary | no |

### `intents.fallbacks`

| Message type | Class | Required data | Optional data | Top level |
|---|---|---|---|---|
| `ovos.skills.fallback.register` | `OvosSkillsFallbackRegisterMessage` | `skill_id` | `priority` | yes |
| `ovos.skills.fallback.deregister` | `OvosSkillsFallbackDeregisterMessage` | `skill_id` | - | yes |
| `ovos.skills.fallback.ping` | `OvosSkillsFallbackPingMessage` | `utterances`, `lang` | `range`, other keys | yes |
| `ovos.skills.fallback.pong` | `OvosSkillsFallbackPongMessage` | `skill_id` | `can_handle`, other keys | yes |
| `ovos.skills.fallback.{skill_id}.request` (dynamic) | `OvosSkillsFallbackRequestMessage` | `skill_id`, `utterances`, `lang` | other keys | yes |
| `ovos.skills.fallback.{skill_id}.start` (dynamic) | `OvosSkillsFallbackStartMessage` | - | free dictionary | yes |
| `ovos.skills.fallback.{skill_id}.response` (dynamic) | `OvosSkillsFallbackResponseMessage` | `result` | `fallback_handler`, other keys | yes |
| `ovos.skills.fallback.{skill_id}.killed` (dynamic) | `OvosSkillsFallbackKilledMessage` | `error` | other keys | yes |
| `ovos.skills.fallback.force_timeout` | `OvosSkillsFallbackForceTimeoutMessage` | `skill_id` | other keys | yes |
| `ovos.fallback.ping` | `OvosFallbackPingMessage` | `utterances`, `lang` | other keys | yes |
| `ovos.fallback.pong` | `OvosFallbackPongMessage` | `skill_id`, `can_handle`, `utterance` | other keys | yes |

### `intents.padatious`

| Message type | Class | Required data | Optional data | Top level |
|---|---|---|---|---|
| `padatious:register_intent` | `PadatiousRegisterIntentMessage` | `name`, `lang` | `file_name`, `samples`, `blacklisted_words`, `slot_blacklist`, `requires_context`, `excludes_context` | no |
| `padatious:register_entity` | `PadatiousRegisterEntityMessage` | `name`, `lang` | `file_name`, `samples`, `blacklist` | no |
| `mycroft.skills.train` | `MycroftSkillsTrainMessage` | - | free dictionary | no |
| `mycroft.skills.trained` | `MycroftSkillsTrainedMessage` | - | free dictionary | no |
| `intent.service.padatious.get` | `IntentServicePadatiousGetMessage` | `utterance` | `lang` | no |
| `intent.service.padatious.reply` | `IntentServicePadatiousReplyMessage` | - | `intent` | no |
| `intent.service.padatious.manifest.get` | `IntentServicePadatiousManifestGetMessage` | - | free dictionary | no |
| `intent.service.padatious.manifest` | `IntentServicePadatiousManifestMessage` | - | `intents` | no |
| `intent.service.padatious.entities.manifest.get` | `IntentServicePadatiousEntitiesManifestGetMessage` | - | free dictionary | no |
| `intent.service.padatious.entities.manifest` | `IntentServicePadatiousEntitiesManifestMessage` | - | `entities` | no |

### `intents.pipeline`

| Message type | Class | Required data | Optional data | Top level |
|---|---|---|---|---|
| `ovos.utterance.handle` | `OvosUtteranceHandleMessage` | `utterances` | `lang`, other keys | yes |
| `ovos.intent.matched` | `OvosIntentMatchedMessage` | `skill_id`, `intent_name`, `lang`, `utterance`, `slots`, `pipeline_id` | other keys | yes |
| `ovos.intent.unmatched` | `OvosIntentUnmatchedMessage` | - | `utterances`, `lang`, other keys | yes |
| `ovos.intent.handler.start` | `OvosIntentHandlerStartMessage` | `skill_id`, `intent_name` | other keys | yes |
| `ovos.intent.handler.complete` | `OvosIntentHandlerCompleteMessage` | `skill_id`, `intent_name` | other keys | yes |
| `ovos.intent.handler.error` | `OvosIntentHandlerErrorMessage` | `skill_id`, `intent_name`, `exception` | other keys | yes |

### `intents.registration`

| Message type | Class | Required data | Optional data | Top level |
|---|---|---|---|---|
| `ovos.intent.register.keyword` | `OvosIntentRegisterKeywordMessage` | `skill_id`, `intent_name`, `lang` | `required`, `optional`, `one_of`, `excluded`, other keys | yes |
| `ovos.intent.register.template` | `OvosIntentRegisterTemplateMessage` | `skill_id`, `intent_name`, `lang`, `samples` | `blacklist`, `required_slots`, other keys | yes |
| `ovos.entity.register` | `OvosEntityRegisterMessage` | `skill_id`, `entity_name`, `lang`, `samples` | other keys | yes |
| `ovos.intent.deregister` | `OvosIntentDeregisterMessage` | `skill_id`, `intent_name` | `lang`, other keys | yes |
| `ovos.intent.enable` | `OvosIntentEnableMessage` | `skill_id`, `intent_name` | `lang`, other keys | yes |
| `ovos.intent.disable` | `OvosIntentDisableMessage` | `skill_id`, `intent_name` | `lang`, other keys | yes |
| `ovos.entity.deregister` | `OvosEntityDeregisterMessage` | `skill_id`, `entity_name` | `lang`, other keys | yes |
| `ovos.skill.deregister` | `OvosSkillDeregisterMessage` | `skill_id` | other keys | yes |
| `ovos.intent.list` | `OvosIntentListMessage` | - | `skill_id`, `lang`, `session_id`, other keys | yes |
| `ovos.intent.list.response` | `OvosIntentListResponseMessage` | `ok` | `intents`, other keys | yes |
| `ovos.intent.describe` | `OvosIntentDescribeMessage` | `skill_id`, `intent_name`, `lang` | `method`, `session_id`, other keys | yes |
| `ovos.intent.describe.response` | `OvosIntentDescribeResponseMessage` | `ok` | `definitions`, `error`, other keys | yes |

### `intents.stop`

| Message type | Class | Required data | Optional data | Top level |
|---|---|---|---|---|
| `stop:global` | `StopGlobalMessage` | - | free dictionary | yes |
| `stop:skill` | `StopSkillMessage` | `skill_id` | - | yes |
| `mycroft.stop` | `MycroftStopMessage` | - | free dictionary | yes |
| `{skill_id}.stop.ping` (dynamic) | `SkillStopPingMessage` | `skill_id` | other keys | yes |
| `skill.stop.pong` | `SkillStopPongMessage` | `skill_id` | `can_handle`, other keys | yes |
| `{skill_id}.stop` (dynamic) | `SkillStopRequestMessage` | - | free dictionary | yes |
| `{skill_id}.stop.response` (dynamic) | `SkillStopResponseMessage` | `result` | `error`, other keys | yes |
| `mycroft.skills.abort_question` | `MycroftSkillsAbortQuestionMessage` | `skill_id` | - | yes |
| `mycroft.skills.abort_execution` | `MycroftSkillsAbortExecutionMessage` | `skill_id` | - | yes |
| `ovos.skills.converse.force_timeout` | `OvosSkillsConverseForceTimeoutMessage` | `skill_id` | - | yes |
| `mycroft.audio.speech.stop` | `MycroftAudioSpeechStopMessage` | - | `skill_id`, other keys | yes |
| `mycroft.stop.handled` | `MycroftStopHandledMessage` | `by` | - | yes |

### `listener.opm`

| Message type | Class | Required data | Optional data | Top level |
|---|---|---|---|---|
| `ovos.languages.stt` | `OvosLanguagesSttMessage` | - | free dictionary | yes |
| `ovos.languages.stt.response` | `OvosLanguagesSttResponseMessage` | `langs` | - | yes |
| `opm.stt.query` | `OpmSttQueryMessage` | - | free dictionary | yes |
| `opm.stt.query.response` | `OpmSttQueryResponseMessage` | `plugins`, `langs`, `configs`, `options` | - | yes |
| `opm.ww.query` | `OpmWwQueryMessage` | - | free dictionary | yes |
| `opm.ww.query.response` | `OpmWwQueryResponseMessage` | `plugins`, `langs`, `configs`, `options` | - | yes |
| `opm.vad.query` | `OpmVadQueryMessage` | - | free dictionary | yes |
| `opm.vad.query.response` | `OpmVadQueryResponseMessage` | `plugins`, `langs`, `configs`, `options` | - | yes |
| `opm.microphone` | `OpmMicrophoneQueryMessage` | - | free dictionary | no |
| `opm.microphone.response` | `OpmMicrophoneQueryResponseMessage` | `plugins`, `configs` | `options` | no |

### `listener.recognizer_loop`

| Message type | Class | Required data | Optional data | Top level |
|---|---|---|---|---|
| `recognizer_loop:b64_transcribe` | `RecognizerLoopB64TranscribeMessage` | `audio_b64` | `lang`, `context` | yes |
| `recognizer_loop:b64_transcribe.response` | `RecognizerLoopB64TranscribeResponseMessage` | `transcriptions`, `lang` | other keys | yes |
| `recognizer_loop:b64_audio` | `RecognizerLoopB64AudioMessage` | `audio_b64` | `lang`, `context` | yes |
| `recognizer_loop:b64_audio.response` | `RecognizerLoopB64AudioResponseMessage` | - | free dictionary | yes |
| `recognizer_loop:record_stop` | `RecognizerLoopRecordStopMessage` | - | free dictionary | yes |
| `recognizer_loop:state.set` | `RecognizerLoopStateSetMessage` | `state` | - | yes |
| `recognizer_loop:state.get` | `RecognizerLoopStateGetMessage` | - | free dictionary | yes |
| `recognizer_loop:state.get.response` | `RecognizerLoopStateResponseMessage` | `state` | - | yes |
| `recognizer_loop:record_begin` | `RecognizerLoopRecordBeginMessage` | - | free dictionary | yes |
| `recognizer_loop:record_end` | `RecognizerLoopRecordEndMessage` | - | free dictionary | yes |
| `recognizer_loop:speech.recognition.unknown` | `RecognizerLoopSpeechRecognitionUnknownMessage` | - | free dictionary | yes |
| `recognizer_loop:wakeword` | `RecognizerLoopWakeWordMessage` | `key_phrase`, `engine`, `time`, `sessionId`, `accountId`, `model` | `utterance`, `sound`, `listen`, `event`, `filename` | yes |
| `recognizer_loop:hotword` | `RecognizerLoopHotwordMessage` | `key_phrase`, `engine`, `time`, `sessionId`, `accountId`, `model` | `utterance`, `sound`, `listen`, `event`, `filename` | yes |
| `recognizer_loop:stopword` | `RecognizerLoopStopwordMessage` | `key_phrase`, `engine`, `time`, `sessionId`, `accountId`, `model` | `utterance`, `sound`, `listen`, `event`, `filename` | yes |
| `recognizer_loop:wakeupword` | `RecognizerLoopWakeupWordMessage` | `key_phrase`, `engine`, `time`, `sessionId`, `accountId`, `model` | `utterance`, `sound`, `listen`, `event`, `filename` | yes |
| `recognizer_loop:utterance` | `RecognizerLoopUtteranceMessage` | `utterances`, `lang` | `filename`, `transcriptions`, `transcription`, `recording_name`, other keys | yes |
| `recognizer_loop:sleep` | `RecognizerLoopSleepMessage` | - | free dictionary | yes |
| `recognizer_loop:wake_up` | `RecognizerLoopWakeUpMessage` | - | free dictionary | yes |
| `mycroft.awoken` | `MycroftAwokenMessage` | - | free dictionary | yes |
| `mycroft.mic.mute` | `MycroftMicMuteMessage` | - | free dictionary | yes |
| `mycroft.mic.unmute` | `MycroftMicUnmuteMessage` | - | free dictionary | yes |
| `mycroft.mic.mute.toggle` | `MycroftMicMuteToggleMessage` | - | free dictionary | yes |
| `mycroft.mic.get_status` | `MycroftMicGetStatusMessage` | - | free dictionary | yes |
| `mycroft.mic.get_status.response` | `MycroftMicGetStatusResponseMessage` | `status` | - | yes |
| `mycroft.mic.listen` | `MycroftMicListenMessage` | - | free dictionary | yes |
| `recognizer_loop:utterance_start` | `RecognizerLoopUtteranceStartMessage` | - | free dictionary | no |
| `recognizer_loop:recognition_unknown` | `RecognizerLoopRecognitionUnknownMessage` | - | free dictionary | no |
| `recognizer_loop:state` | `RecognizerLoopStateMessage` | - | free dictionary | no |
| `mycroft.mic.is_muted.response` | `MicIsMutedResponseMessage` | - | free dictionary | no |
| `mycroft.speech.recognition.unknown` | `MycroftSpeechRecognitionUnknownMessage` | - | free dictionary | no |

### `phal.brightness`

| Message type | Class | Required data | Optional data | Top level |
|---|---|---|---|---|
| `phal.brightness.control.get` | `PhalBrightnessControlGetMessage` | - | free dictionary | yes |
| `phal.brightness.control.get.response` | `PhalBrightnessControlGetResponseMessage` | `brightness` | - | yes |
| `phal.brightness.control.set` | `PhalBrightnessControlSetMessage` | `brightness` | - | yes |
| `phal.brightness.control.sync` | `PhalBrightnessControlSyncMessage` | - | free dictionary | yes |
| `phal.brightness.control.auto.dim.update` | `PhalBrightnessControlAutoDimUpdateMessage` | `auto_dim` | - | yes |
| `phal.brightness.control.auto.night.mode.enabled` | `PhalBrightnessControlAutoNightModeEnabledMessage` | - | free dictionary | yes |

### `phal.camera`

| Message type | Class | Required data | Optional data | Top level |
|---|---|---|---|---|
| `ovos.phal.camera.ping` | `OvosPhalCameraPingMessage` | - | free dictionary | yes |
| `ovos.phal.camera.pong` | `OvosPhalCameraPongMessage` | - | free dictionary | yes |
| `ovos.phal.camera.open` | `OvosPhalCameraOpenMessage` | - | free dictionary | yes |
| `ovos.phal.camera.close` | `OvosPhalCameraCloseMessage` | - | free dictionary | yes |
| `ovos.phal.camera.get` | `OvosPhalCameraGetMessage` | - | free dictionary | yes |

### `phal.configuration_provider`

| Message type | Class | Required data | Optional data | Top level |
|---|---|---|---|---|
| `ovos.phal.configuration.provider.get` | `OvosPhalConfigurationProviderGetMessage` | - | `group` | yes |
| `ovos.phal.configuration.provider.get.response` | `OvosPhalConfigurationProviderGetResponseMessage` | - | `config` | yes |
| `ovos.phal.configuration.provider.list.groups` | `OvosPhalConfigurationProviderListGroupsMessage` | - | free dictionary | yes |
| `ovos.phal.configuration.provider.list.groups.response` | `OvosPhalConfigurationProviderListGroupsResponseMessage` | - | `groups` | yes |
| `ovos.phal.configuration.provider.set` | `OvosPhalConfigurationProviderSetMessage` | `group`, `config` | - | yes |

### `phal.connectivity`

| Message type | Class | Required data | Optional data | Top level |
|---|---|---|---|---|
| `ovos.PHAL.internet_check` | `OvosPhalInternetCheckMessage` | - | free dictionary | yes |
| `ovos.PHAL.internet_check.response` | `OvosPhalInternetCheckResponseMessage` | - | `internet_connected`, `network_connected` | yes |
| `mycroft.network.disconnected` | `MycroftNetworkDisconnectedMessage` | - | free dictionary | yes |
| `mycroft.internet.disconnected` | `MycroftInternetDisconnectedMessage` | - | free dictionary | yes |
| `mycroft.network.connected` | `MycroftNetworkConnectedMessage` | - | free dictionary | yes |
| `mycroft.internet.connected` | `MycroftInternetConnectedMessage` | - | free dictionary | yes |
| `mycroft.internet.state` | `MycroftInternetStateMessage` | `connected` | - | yes |
| `mycroft.internet.is_ready` | `MycroftInternetIsReadyMessage` | - | free dictionary | yes |
| `mycroft.network.state` | `MycroftNetworkStateMessage` | `connected` | - | yes |
| `mycroft.paired` | `MycroftPairedMessage` | - | free dictionary | yes |
| `mycroft.not.paired` | `MycroftNotPairedMessage` | - | free dictionary | yes |
| `mycroft.ready.check` | `MycroftReadyCheckMessage` | - | free dictionary | yes |
| `ovos.pairing.process.completed` | `OvosPairingProcessCompletedMessage` | - | free dictionary | yes |
| `ovos.pairing.set.backend` | `OvosPairingSetBackendMessage` | `backend` | - | yes |

### `phal.enclosure`

| Message type | Class | Required data | Optional data | Top level |
|---|---|---|---|---|
| `enclosure.eyes.on` | `EnclosureEyesOnMessage` | - | free dictionary | yes |
| `enclosure.eyes.off` | `EnclosureEyesOffMessage` | - | free dictionary | yes |
| `enclosure.eyes.color` | `EnclosureEyesColorMessage` | `r`, `g`, `b` | - | yes |
| `enclosure.eyes.blink` | `EnclosureEyesBlinkMessage` | `side` | - | yes |
| `enclosure.eyes.spin` | `EnclosureEyesSpinMessage` | - | free dictionary | yes |
| `enclosure.eyes.timedspin` | `EnclosureEyesTimedSpinMessage` | `length` | - | yes |
| `enclosure.eyes.narrow` | `EnclosureEyesNarrowMessage` | - | free dictionary | yes |
| `enclosure.eyes.look` | `EnclosureEyesLookMessage` | `side` | - | yes |
| `enclosure.eyes.level` | `EnclosureEyesLevelMessage` | `level` | - | yes |
| `enclosure.eyes.volume` | `EnclosureEyesVolumeMessage` | `volume` | - | yes |
| `enclosure.eyes.fill` | `EnclosureEyesFillMessage` | `percentage` | - | yes |
| `enclosure.eyes.reset` | `EnclosureEyesResetMessage` | - | free dictionary | yes |
| `enclosure.eyes.setpixel` | `EnclosureEyesSetPixelMessage` | `idx`, `r`, `g`, `b` | - | yes |
| `enclosure.mouth.reset` | `EnclosureMouthResetMessage` | - | free dictionary | yes |
| `enclosure.mouth.talk` | `EnclosureMouthTalkMessage` | - | free dictionary | yes |
| `enclosure.mouth.think` | `EnclosureMouthThinkMessage` | - | free dictionary | yes |
| `enclosure.mouth.listen` | `EnclosureMouthListenMessage` | - | free dictionary | yes |
| `enclosure.mouth.smile` | `EnclosureMouthSmileMessage` | - | free dictionary | yes |
| `enclosure.mouth.viseme` | `EnclosureMouthVisemeMessage` | `code` | - | yes |
| `enclosure.mouth.viseme_list` | `EnclosureMouthVisemeListMessage` | `start`, `visemes` | - | yes |
| `enclosure.mouth.display` | `EnclosureMouthDisplayMessage` | `img_code` | `xOffset`, `yOffset`, `clearPrev` | yes |
| `enclosure.mouth.text` | `EnclosureMouthTextMessage` | `text` | - | yes |
| `enclosure.mouth.events.activate` | `EnclosureMouthEventsActivateMessage` | - | free dictionary | yes |
| `enclosure.mouth.events.deactivate` | `EnclosureMouthEventsDeactivateMessage` | - | free dictionary | yes |
| `enclosure.reset` | `EnclosureResetMessage` | - | free dictionary | yes |
| `enclosure.started` | `EnclosureStartedMessage` | - | free dictionary | yes |
| `enclosure.notify.no_internet` | `EnclosureNotifyNoInternetMessage` | - | free dictionary | yes |
| `enclosure.system.reset` | `EnclosureSystemResetMessage` | - | free dictionary | yes |
| `enclosure.system.mute` | `EnclosureSystemMuteMessage` | - | free dictionary | yes |
| `enclosure.system.unmute` | `EnclosureSystemUnmuteMessage` | - | free dictionary | yes |
| `enclosure.system.blink` | `EnclosureSystemBlinkMessage` | `times` | - | no |
| `enclosure.eyes.rgb.get` | `EnclosureEyesRgbGetMessage` | - | free dictionary | no |
| `enclosure.eyes.rgb` | `EnclosureEyesRgbMessage` | `pixels` | - | no |
| `enclosure.mouth.display_image` | `EnclosureMouthDisplayImageMessage` | `img_path` | `xOffset`, `yOffset`, `invert`, `clearPrev` | no |
| `enclosure.weather.display` | `EnclosureWeatherDisplayMessage` | `img_code`, `temp` | - | no |
| `enclosure.active_skill` | `EnclosureActiveSkillMessage` | `skill_id` | - | no |
| `mycroft.eyes.default` | `MycroftEyesDefaultMessage` | - | free dictionary | no |
| `ovos.mk1.display_date` | `OvosMk1DisplayDateMessage` | `text` | - | no |
| `ovos.mk1.display_time` | `OvosMk1DisplayTimeMessage` | `text` | - | no |

### `phal.ggwave`

| Message type | Class | Required data | Optional data | Top level |
|---|---|---|---|---|
| `ovos.ggwave.enable` | `OvosGgwaveEnableMessage` | - | free dictionary | no |
| `ovos.ggwave.disable` | `OvosGgwaveDisableMessage` | - | free dictionary | no |
| `ovos.ggwave.enabled` | `GgwaveEnabledMessage` | - | free dictionary | no |
| `ovos.ggwave.disabled` | `GgwaveDisabledMessage` | - | free dictionary | no |

### `phal.network_manager`

| Message type | Class | Required data | Optional data | Top level |
|---|---|---|---|---|
| `ovos.phal.nm.scan` | `OvosPhalNmScanMessage` | - | free dictionary | yes |
| `ovos.phal.nm.scan.complete` | `OvosPhalNmScanCompleteMessage` | - | `networks` | yes |
| `ovos.phal.nm.connect` | `OvosPhalNmConnectMessage` | `bssid` | `password` | yes |
| `ovos.phal.nm.connect.open.network` | `OvosPhalNmConnectOpenNetworkMessage` | `bssid` | - | yes |
| `ovos.phal.nm.connection.successful` | `OvosPhalNmConnectionSuccessfulMessage` | `bssid` | - | yes |
| `ovos.phal.nm.connection.failure` | `OvosPhalNmConnectionFailureMessage` | `bssid`, `error` | - | yes |
| `ovos.phal.nm.disconnect` | `OvosPhalNmDisconnectMessage` | - | free dictionary | yes |
| `ovos.phal.nm.disconnection.successful` | `OvosPhalNmDisconnectionSuccessfulMessage` | - | free dictionary | yes |
| `ovos.phal.nm.disconnection.failure` | `OvosPhalNmDisconnectionFailureMessage` | `error` | - | yes |
| `ovos.phal.nm.forget` | `OvosPhalNmForgetMessage` | `bssid` | - | yes |
| `ovos.phal.nm.forget.successful` | `OvosPhalNmForgetSuccessfulMessage` | `bssid` | - | yes |
| `ovos.phal.nm.forget.failure` | `OvosPhalNmForgetFailureMessage` | `bssid`, `error` | - | yes |
| `ovos.phal.nm.is.connected` | `OvosPhalNmIsConnectedMessage` | - | free dictionary | yes |
| `ovos.phal.nm.is.not.connected` | `OvosPhalNmIsNotConnectedMessage` | - | free dictionary | yes |
| `ovos.phal.nm.get.connected` | `OvosPhalNmGetConnectedMessage` | - | free dictionary | yes |
| `ovos.phal.nm.reconnect` | `OvosPhalNmReconnectMessage` | - | free dictionary | yes |
| `ovos.phal.nm.set.backend` | `OvosPhalNmSetBackendMessage` | `backend` | - | yes |
| `ovos.phal.nm.backend.not.supported` | `OvosPhalNmBackendNotSupportedMessage` | - | free dictionary | yes |

### `phal.oauth`

| Message type | Class | Required data | Optional data | Top level |
|---|---|---|---|---|
| `oauth.ping` | `OauthPingMessage` | - | free dictionary | yes |
| `oauth.register` | `OauthRegisterMessage` | `skill_id`, `client_id`, `client_secret`, `auth_endpoint`, `token_endpoint`, `callback_url` | - | yes |
| `oauth.get` | `OauthGetMessage` | `skill_id` | - | yes |
| `oauth.get.app.host.info` | `OauthGetAppHostInfoMessage` | - | free dictionary | yes |
| `oauth.start` | `OauthStartMessage` | `skill_id` | - | yes |
| `oauth.refresh` | `OauthRefreshMessage` | `skill_id` | - | yes |
| `oauth.generate.qr.request` | `OauthGenerateQrRequestMessage` | `skill_id` | - | yes |
| `ovos.shell.oauth.display.qr.code` | `OvosShellOauthDisplayQrCodeMessage` | `qr_code` | - | yes |
| `ovos.shell.oauth.register.credentials` | `OvosShellOauthRegisterCredentialsMessage` | `skill_id`, `credentials` | - | yes |

### `phal.sensors`

| Message type | Class | Required data | Optional data | Top level |
|---|---|---|---|---|
| `ovos.phal.sensor` | `OvosPhalSensorMessage` | `sensor_id`, `value` | `unit` | yes |
| `ovos.phal.binary_sensor` | `OvosPhalBinarySensorMessage` | `sensor_id`, `value` | - | yes |

### `phal.system`

| Message type | Class | Required data | Optional data | Top level |
|---|---|---|---|---|
| `system.reboot` | `SystemRebootMessage` | - | free dictionary | yes |
| `system.reboot.start` | `SystemRebootStartMessage` | - | free dictionary | yes |
| `system.shutdown` | `SystemShutdownMessage` | - | free dictionary | yes |
| `system.shutdown.start` | `SystemShutdownStartMessage` | - | free dictionary | yes |
| `system.factory.reset` | `SystemFactoryResetMessage` | - | free dictionary | yes |
| `system.factory.reset.ping` | `SystemFactoryResetPingMessage` | - | free dictionary | yes |
| `system.factory.reset.register` | `SystemFactoryResetRegisterMessage` | `skill_id`, `callback_msg` | - | yes |
| `system.factory.reset.phal` | `SystemFactoryResetPhalMessage` | - | free dictionary | yes |
| `system.factory.reset.phal.complete` | `SystemFactoryResetPhalCompleteMessage` | - | free dictionary | yes |
| `system.ssh.enable` | `SystemSshEnableMessage` | - | free dictionary | yes |
| `system.ssh.enabled` | `SystemSshEnabledMessage` | - | free dictionary | yes |
| `system.ssh.disable` | `SystemSshDisableMessage` | - | free dictionary | yes |
| `system.ssh.disabled` | `SystemSshDisabledMessage` | - | free dictionary | yes |
| `system.ssh.status` | `SystemSshStatusMessage` | `enabled` | - | yes |
| `system.mycroft.service.restart` | `SystemMycroftServiceRestartMessage` | - | free dictionary | yes |
| `system.mycroft.service.restart.start` | `SystemMycroftServiceRestartStartMessage` | - | free dictionary | yes |
| `system.clock.synced` | `SystemClockSyncedMessage` | - | free dictionary | yes |
| `system.configure.language` | `SystemConfigureLanguageMessage` | `lang` | - | yes |
| `system.configure.language.complete` | `SystemConfigureLanguageCompleteMessage` | `lang` | - | yes |
| `system.display.homescreen` | `SystemDisplayHomescreenMessage` | - | free dictionary | yes |
| `system.wifi.setup` | `SystemWifiSetupMessage` | - | free dictionary | yes |
| `system.factory.reset.start` | `SystemFactoryResetStartMessage` | - | free dictionary | no |
| `system.factory.reset.complete` | `SystemFactoryResetCompleteMessage` | - | free dictionary | no |

### `phal.termux`

| Message type | Class | Required data | Optional data | Top level |
|---|---|---|---|---|
| `ovos.phal.phone.call` | `OvosPhalPhoneCallMessage` | `number` | - | no |
| `ovos.phal.phone.contacts` | `OvosPhalPhoneContactsMessage` | - | free dictionary | no |
| `ovos.phal.phone.sms.list` | `OvosPhalPhoneSmsListMessage` | - | free dictionary | no |
| `ovos.phal.phone.sms.send` | `OvosPhalPhoneSmsSendMessage` | `number`, `message` | - | no |

### `phal.volume`

| Message type | Class | Required data | Optional data | Top level |
|---|---|---|---|---|
| `mycroft.volume.get` | `MycroftVolumeGetMessage` | - | free dictionary | yes |
| `mycroft.volume.get.response` | `MycroftVolumeGetResponseMessage` | `percent`, `muted` | - | yes |
| `volume.set.percent` | `VolumeSetPercentMessage` | `percent` | - | yes |
| `mycroft.volume.increase` | `MycroftVolumeIncreaseMessage` | `percent` | - | yes |
| `mycroft.volume.decrease` | `MycroftVolumeDecreaseMessage` | `percent` | - | yes |
| `mycroft.volume.set` | `MycroftVolumeSetMessage` | - | `percent`, `play_sound` | yes |
| `mycroft.volume.unmute` | `MycroftVolumeUnmuteMessage` | - | free dictionary | yes |
| `mycroft.volume.mute` | `MycroftVolumeMuteMessage` | - | free dictionary | yes |
| `mycroft.volume.mute.toggle` | `MycroftVolumeMuteToggleMessage` | - | free dictionary | no |
| `mycroft.volume.set.gui` | `MycroftVolumeSetGuiMessage` | `percent` | - | no |
| `mycroft.volume.get.sliding.panel` | `MycroftVolumeGetSlidingPanelMessage` | - | free dictionary | no |

### `phal.wallpaper`

| Message type | Class | Required data | Optional data | Top level |
|---|---|---|---|---|
| `ovos.wallpaper.manager.register.provider` | `OvosWallpaperManagerRegisterProviderMessage` | `provider_name` | - | yes |
| `ovos.wallpaper.manager.set.active.provider` | `OvosWallpaperManagerSetActiveProviderMessage` | `provider_name` | - | yes |
| `ovos.wallpaper.manager.get.active.provider` | `OvosWallpaperManagerGetActiveProviderMessage` | - | free dictionary | yes |
| `ovos.wallpaper.manager.get.registered.providers` | `OvosWallpaperManagerGetRegisteredProvidersMessage` | - | free dictionary | yes |
| `ovos.wallpaper.manager.set.wallpaper` | `OvosWallpaperManagerSetWallpaperMessage` | `url` | - | yes |
| `ovos.wallpaper.manager.get.wallpaper` | `OvosWallpaperManagerGetWallpaperMessage` | - | free dictionary | yes |
| `ovos.wallpaper.manager.change.wallpaper` | `OvosWallpaperManagerChangeWallpaperMessage` | - | free dictionary | yes |
| `ovos.wallpaper.manager.get.collection` | `OvosWallpaperManagerGetCollectionMessage` | - | free dictionary | yes |
| `ovos.wallpaper.manager.get.collection.from.provider` | `OvosWallpaperManagerGetCollectionFromProviderMessage` | `provider_name` | - | yes |
| `ovos.wallpaper.manager.update.collection` | `OvosWallpaperManagerUpdateCollectionMessage` | - | `collection` | yes |
| `ovos.wallpaper.manager.collect.collection.response` | `OvosWallpaperManagerCollectCollectionResponseMessage` | `provider_name` | `collection` | yes |
| `ovos.wallpaper.manager.get.auto.rotation` | `OvosWallpaperManagerGetAutoRotationMessage` | - | free dictionary | yes |
| `ovos.wallpaper.manager.enable.auto.rotation` | `OvosWallpaperManagerEnableAutoRotationMessage` | - | free dictionary | yes |
| `ovos.wallpaper.manager.disable.auto.rotation` | `OvosWallpaperManagerDisableAutoRotationMessage` | - | free dictionary | yes |
| `ovos.wallpaper.manager.auto.rotation.enabled` | `OvosWallpaperManagerAutoRotationEnabledMessage` | - | free dictionary | yes |
| `ovos.wallpaper.manager.auto.rotation.disabled` | `OvosWallpaperManagerAutoRotationDisabledMessage` | - | free dictionary | yes |
| `ovos.wallpaper.manager.loaded` | `OvosWallpaperManagerLoadedMessage` | - | free dictionary | yes |
| `ovos.phal.wallpaper.manager.provider.registered` | `OvosPhalWallpaperManagerProviderRegisteredMessage` | - | free dictionary | no |

### `phal.wifi_setup`

| Message type | Class | Required data | Optional data | Top level |
|---|---|---|---|---|
| `ovos.phal.wifi.plugin.alive` | `OvosPhalWifiPluginAliveMessage` | - | free dictionary | yes |
| `ovos.phal.wifi.plugin.register.client` | `OvosPhalWifiPluginRegisterClientMessage` | `client_id` | - | yes |
| `ovos.phal.wifi.plugin.client.registered` | `OvosPhalWifiPluginClientRegisteredMessage` | `client_id` | - | yes |
| `ovos.phal.wifi.plugin.client.registration.failure` | `OvosPhalWifiPluginClientRegistrationFailureMessage` | `client_id`, `error` | - | yes |
| `ovos.phal.wifi.plugin.deregister.client` | `OvosPhalWifiPluginDeregisterClientMessage` | `client_id` | - | yes |
| `ovos.phal.wifi.plugin.client.deregistered` | `OvosPhalWifiPluginClientDeregisteredMessage` | `client_id` | - | yes |
| `ovos.phal.wifi.plugin.set.active.client` | `OvosPhalWifiPluginSetActiveClientMessage` | `client_id` | - | yes |
| `ovos.phal.wifi.plugin.remove.active.client` | `OvosPhalWifiPluginRemoveActiveClientMessage` | `client_id` | - | yes |
| `ovos.phal.wifi.plugin.get.registered.clients` | `OvosPhalWifiPluginGetRegisteredClientsMessage` | - | free dictionary | yes |
| `ovos.phal.wifi.plugin.registered.clients` | `OvosPhalWifiPluginRegisteredClientsMessage` | - | `clients` | yes |
| `ovos.phal.wifi.plugin.user.activated` | `OvosPhalWifiPluginUserActivatedMessage` | - | free dictionary | yes |
| `ovos.phal.wifi.plugin.setup.launched` | `OvosPhalWifiPluginSetupLaunchedMessage` | - | free dictionary | yes |
| `ovos.phal.wifi.plugin.setup.failed` | `OvosPhalWifiPluginSetupFailedMessage` | `error` | - | yes |
| `ovos.phal.wifi.plugin.stop.setup.event` | `OvosPhalWifiPluginStopSetupEventMessage` | - | free dictionary | yes |
| `ovos.phal.wifi.plugin.skip.setup` | `OvosPhalWifiPluginSkipSetupMessage` | - | free dictionary | yes |
| `ovos.phal.wifi.plugin.fully.offline` | `OvosPhalWifiPluginFullyOfflineMessage` | - | free dictionary | yes |
| `ovos.phal.wifi.plugin.status` | `OvosPhalWifiPluginStatusMessage` | `status` | - | yes |
| `ovos.phal.wifi.plugin.client.select` | `OvosPhalWifiPluginClientSelectMessage` | `client_id` | - | yes |
| `ovos.phal.wifi.plugin.client.select.page.removed` | `OvosPhalWifiPluginClientSelectPageRemovedMessage` | - | free dictionary | yes |
| `ovos.phal.wifi.plugin.client.setup.failure` | `OvosPhalWifiPluginClientSetupFailureMessage` | `client_id`, `error` | - | yes |
| `ovos.wifi.setup.completed` | `OvosWifiSetupCompletedMessage` | - | free dictionary | yes |
| `ovos.phal.wifi.scan` | `OvosPhalWifiScanMessage` | - | free dictionary | yes |
| `ovos.phal.wifi.info` | `OvosPhalWifiInfoMessage` | `ssid`, `connected` | - | yes |

### `skills`

| Message type | Class | Required data | Optional data | Top level |
|---|---|---|---|---|
| `mycroft.skills.loaded` | `MycroftSkillsLoadedMessage` | `path`, `id` | - | no |
| `mycroft.skills.loading` | `MycroftSkillsLoadingMessage` | `path`, `id` | - | no |
| `mycroft.skill.handler.start` | `MycroftSkillHandlerStartMessage` | `handler`, `skill_id` | other keys | no |
| `mycroft.skill.handler.complete` | `MycroftSkillHandlerCompleteMessage` | `handler`, `skill_id`, `duration` | other keys | no |
| `mycroft.skill.handler.error` | `MycroftSkillHandlerErrorMessage` | `handler`, `skill_id`, `traceback` | other keys | no |
| `mycroft.skills.idle` | `MycroftSkillsIdleMessage` | - | free dictionary | no |
| `mycroft.skills.check_active` | `MycroftSkillsCheckActiveMessage` | - | free dictionary | no |
| `mycroft.skills.active` | `MycroftSkillsActiveMessage` | `skill_id` | other keys | no |

### `skills.alerts`

| Message type | Class | Required data | Optional data | Top level |
|---|---|---|---|---|
| `ovos.alerts.cancel_alarm` | `OvosAlertsCancelAlarmMessage` | - | free dictionary | no |
| `ovos.alerts.dismiss_notification` | `OvosAlertsDismissNotificationMessage` | - | free dictionary | no |
| `ovos.alerts.get_alerts` | `OvosAlertsGetAlertsMessage` | - | free dictionary | no |
| `ovos.alerts.snooze_alarm` | `OvosAlertsSnoozeAlarmMessage` | - | free dictionary | no |
| `ovos.gui.show.active.alarms` | `OvosGuiShowActiveAlarmsMessage` | - | free dictionary | no |
| `ovos.gui.show.active.timers` | `OvosGuiShowActiveTimersMessage` | - | free dictionary | no |

### `skills.common_query`

| Message type | Class | Required data | Optional data | Top level |
|---|---|---|---|---|
| `question:query` | `QuestionQueryMessage` | `phrase` | other keys | yes |
| `question:action` | `QuestionActionMessage` | `phrase`, `skill_id` | `callback_data`, other keys | yes |
| `ovos.common_query.ping` | `OvosCommonQueryPingMessage` | - | free dictionary | yes |
| `ovos.common_query.pong` | `OvosCommonQueryPongMessage` | `utterance`, `skill_id`, `can_answer` | `latency_ms`, other keys | yes |
| `ovos.common_query.pong` | `OvosCommonQueryPongLegacyMessage` | `skill_id` | `is_classic_cq`, other keys | yes |
| `question:query.response` | `QuestionQueryResponseMessage` | `phrase`, `skill_id`, `searching` | `answer`, `handles_speech`, `callback_data`, `conf`, other keys | yes |
| `common_query.question` | `CommonQueryQuestionMessage` | `utterance` | - | no |
| `play:query` | `PlayQueryMessage` | `phrase` | - | no |
| `play:query.response` | `PlayQueryResponseMessage` | `phrase`, `skill_id`, `conf` | `callback_data`, `searching` | no |
| `question:query.handling` | `QuestionQueryHandlingMessage` | - | free dictionary | no |

### `skills.game`

| Message type | Class | Required data | Optional data | Top level |
|---|---|---|---|---|
| `ovos.common_play.skill.play` | `OvosCommonPlaySkillPlayMessage` | `skill_id`, `skill_name`, `thumbnail`, `playlist` | other keys | yes |
| `{skill_id}.game_cmd` (dynamic) | `SkillGameCommandMessage` | `utterances`, `lang` | other keys | yes |

### `skills.ocp`

| Message type | Class | Required data | Optional data | Top level |
|---|---|---|---|---|
| `ovos.common_play.query` | `OvosCommonPlayQueryMessage` | `phrase` | `question_type`, other keys | yes |
| `ovos.common_play.featured_tracks.play` | `OvosCommonPlayFeaturedTracksPlayMessage` | `skill_id` | other keys | yes |
| `ovos.common_play.skills.get` | `OvosCommonPlaySkillsGetMessage` | - | free dictionary | yes |
| `ovos.common_play.{skill_id}.play` (dynamic) | `OvosCommonPlaySkillPlayMessage` | `media`, `disambiguation`, `playlist` | other keys | as `OvosCommonPlaySkillPlayRequestMessage` |
| `ovos.common_play.{skill_id}.pause` (dynamic) | `OvosCommonPlaySkillPauseMessage` | - | other keys | yes |
| `ovos.common_play.{skill_id}.resume` (dynamic) | `OvosCommonPlaySkillResumeMessage` | - | other keys | yes |
| `ovos.common_play.{skill_id}.next` (dynamic) | `OvosCommonPlaySkillNextMessage` | - | other keys | yes |
| `ovos.common_play.{skill_id}.previous` (dynamic) | `OvosCommonPlaySkillPreviousMessage` | - | other keys | yes |
| `ovos.common_play.{skill_id}.stop` (dynamic) | `OvosCommonPlaySkillStopMessage` | - | other keys | yes |
| `ovos.common_play.search.stop` | `OvosCommonPlaySearchStopMessage` | - | free dictionary | yes |
| `ovos.common_play.announce` | `OvosCommonPlayAnnounceMessage` | `skill_id`, `skill_name`, `thumbnail`, `media_type` | `aliases`, `featured_tracks`, other keys | yes |
| `ovos.common_play.play` | `OvosCommonPlayPlayMessage` | `media`, `disambiguation`, `playlist` | other keys | yes |
| `ovos.common_play.player.state` | `OvosCommonPlayPlayerStateMessage` | `state` | - | yes |
| `ovos.common_play.skill.search_start` | `OvosCommonPlaySkillSearchStartMessage` | `skill_id`, `skill_name`, `thumbnail` | other keys | yes |
| `ovos.common_play.query.response` | `OvosCommonPlayQueryResponseMessage` | `phrase`, `skill_id`, `skill_name`, `thumbnail`, `searching` | `results`, `timeout`, other keys | yes |
| `ovos.common_play.skill.search_end` | `OvosCommonPlaySkillSearchEndMessage` | `skill_id` | other keys | yes |
| `ovos.common_play.register_keyword` | `OvosCommonPlayRegisterKeywordMessage` | `skill_id`, `label`, `media_type` | `samples`, `csv`, other keys | yes |
| `ovos.common_play.deregister_keyword` | `OvosCommonPlayDeregisterKeywordMessage` | `skill_id`, `label`, `media_type` | other keys | yes |
| `ovos.common_play.skills.detach` | `OvosCommonPlaySkillsDetachMessage` | `skill_id` | other keys | yes |
| `ovos.common_play.pause` | `OvosCommonPlayPauseMessage` | - | free dictionary | yes |
| `ovos.common_play.resume` | `OvosCommonPlayResumeMessage` | - | free dictionary | yes |
| `ovos.common_play.stop` | `OvosCommonPlayStopMessage` | - | free dictionary | yes |
| `ovos.common_play.stop.response` | `OvosCommonPlayStopResponseMessage` | `result` | - | yes |
| `ovos.common_play.reset` | `OvosCommonPlayResetMessage` | - | free dictionary | no |
| `ovos.common_play.next` | `OvosCommonPlayNextMessage` | - | free dictionary | yes |
| `ovos.common_play.previous` | `OvosCommonPlayPreviousMessage` | - | free dictionary | yes |
| `ovos.common_play.seek` | `OvosCommonPlaySeekMessage` | - | `seekValue`, `seconds` | yes |
| `ovos.common_play.set_track_position` | `OvosCommonPlaySetTrackPositionMessage` | `position` | - | yes |
| `ovos.common_play.get_track_position` | `OvosCommonPlayGetTrackPositionMessage` | - | free dictionary | yes |
| `ovos.common_play.get_track_length` | `OvosCommonPlayGetTrackLengthMessage` | - | free dictionary | yes |
| `ovos.common_play.playback_time` | `OvosCommonPlayPlaybackTimeMessage` | `position`, `length` | - | yes |
| `ovos.common_play.play_pause` | `OvosCommonPlayPlayPauseMessage` | - | free dictionary | yes |
| `ovos.common_play.simple.play` | `OvosCommonPlaySimplePlayMessage` | `uri` | `mime_type` | yes |
| `ovos.common_play.home` | `OvosCommonPlayHomeMessage` | - | free dictionary | yes |
| `ovos.common_play.ping` | `OvosCommonPlayPingMessage` | - | free dictionary | yes |
| `ovos.common_play.repeat.set` | `OvosCommonPlayRepeatSetMessage` | - | free dictionary | yes |
| `ovos.common_play.repeat.unset` | `OvosCommonPlayRepeatUnsetMessage` | - | free dictionary | yes |
| `ovos.common_play.repeat.toggle` | `OvosCommonPlayRepeatToggleMessage` | - | free dictionary | yes |
| `ovos.common_play.shuffle.set` | `OvosCommonPlayShuffleSetMessage` | - | free dictionary | yes |
| `ovos.common_play.shuffle.unset` | `OvosCommonPlayShuffleUnsetMessage` | - | free dictionary | yes |
| `ovos.common_play.shuffle.toggle` | `OvosCommonPlayShuffleToggleMessage` | - | free dictionary | yes |
| `ovos.common_play.playlist.queue` | `OvosCommonPlayPlaylistQueueMessage` | `media` | - | yes |
| `ovos.common_play.playlist.set` | `OvosCommonPlayPlaylistSetMessage` | `playlist` | - | yes |
| `ovos.common_play.playlist.clear` | `OvosCommonPlayPlaylistClearMessage` | - | free dictionary | yes |
| `ovos.common_play.playlist.play` | `OvosCommonPlayPlaylistPlayMessage` | - | free dictionary | yes |
| `ovos.common_play.track_info` | `OvosCommonPlayTrackInfoMessage` | - | free dictionary | yes |
| `ovos.common_play.track_info.response` | `OvosCommonPlayTrackInfoResponseMessage` | - | other keys | yes |
| `ovos.common_play.track.state` | `OvosCommonPlayTrackStateMessage` | `state` | - | yes |
| `ovos.common_play.status` | `OvosCommonPlayStatusMessage` | - | free dictionary | yes |
| `ovos.common_play.status.response` | `OvosCommonPlayStatusResponseMessage` | - | `playback_type`, `media_type`, `player_state`, `loop_state`, `media_state`, `shuffle`, `playlist_position`, `playlist_size`, `title`, `artist`, `image`, other keys | yes |
| `ovos.common_play.player.status` | `OvosCommonPlayPlayerStatusMessage` | - | `state`, other keys | yes |
| `ovos.common_play.list_backends` | `OvosCommonPlayListBackendsMessage` | - | free dictionary | yes |
| `ovos.common_play.like` | `OvosCommonPlayLikeMessage` | - | free dictionary | yes |
| `ovos.common_play.unlike` | `OvosCommonPlayUnlikeMessage` | - | free dictionary | yes |
| `ovos.common_play.liked_tracks.play` | `OvosCommonPlayLikedTracksPlayMessage` | - | free dictionary | yes |
| `ovos.common_play.search` | `OvosCommonPlaySearchMessage` | `phrase` | - | yes |
| `ovos.common_play.play_search` | `OvosCommonPlayPlaySearchMessage` | `phrase` | - | yes |
| `ovos.common_play.search.start` | `OvosCommonPlaySearchStartMessage` | `phrase` | - | yes |
| `ovos.common_play.search.end` | `OvosCommonPlaySearchEndMessage` | - | free dictionary | yes |
| `ovos.common_play.search.populate` | `OvosCommonPlaySearchPopulateMessage` | - | `results` | yes |
| `ovos.common_play.search.play` | `OvosCommonPlaySearchPlayMessage` | - | free dictionary | yes |
| `ovos.common_play.gui.enable_app_timeout` | `OvosCommonPlayGuiEnableAppTimeoutMessage` | - | free dictionary | yes |
| `ovos.common_play.gui.set_app_timeout` | `OvosCommonPlayGuiSetAppTimeoutMessage` | `timeout` | - | yes |
| `ovos.common_play.gui.timeout.mode` | `OvosCommonPlayGuiTimeoutModeMessage` | `mode` | - | yes |
| `ovos.common_play.SEI.get` | `OvosCommonPlaySeiGetMessage` | - | free dictionary | yes |
| `ovos.common_play.SEI.get.response` | `OvosCommonPlaySeiGetResponseMessage` | - | `extensions` | yes |
| `ovos.common_play.get_track_length.response` | `OvosCommonPlayGetTrackLengthResponseMessage` | - | free dictionary | no |
| `ovos.common_play.get_track_position.response` | `OvosCommonPlayGetTrackPositionResponseMessage` | - | free dictionary | no |
| `ovos.common_play.list_backends.response` | `OvosCommonPlayListBackendsResponseMessage` | - | free dictionary | no |
| `ovos.common_play.mpris.now_playing` | `OvosCommonPlayMprisNowPlayingMessage` | - | free dictionary | no |
| `ovos.common_play.pong` | `OvosCommonPlayPongMessage` | - | free dictionary | no |

### `skills.persona`

| Message type | Class | Required data | Optional data | Top level |
|---|---|---|---|---|
| `persona:query` | `PersonaQueryMessage` | - | `persona` | no |
| `persona:summon` | `PersonaSummonMessage` | `persona` | - | no |
| `persona:release` | `PersonaReleaseMessage` | - | free dictionary | no |
| `persona:list` | `PersonaListMessage` | - | free dictionary | no |
| `persona:check` | `PersonaCheckMessage` | - | free dictionary | no |
| `ovos.persona.install.index` | `OvosPersonaInstallIndexMessage` | - | free dictionary | no |
| `ovos.persona.tools.discover` | `OvosPersonaToolsDiscoverMessage` | - | free dictionary | no |
| `ovos.persona.tools.discover.response` | `OvosPersonaToolsDiscoverResponseMessage` | - | free dictionary | no |

### `skills.screenshot`

| Message type | Class | Required data | Optional data | Top level |
|---|---|---|---|---|
| `ovos.display.screenshot.get` | `OvosDisplayScreenshotGetMessage` | - | free dictionary | no |
| `ovos.display.screenshot.get.response` | `OvosDisplayScreenshotGetResponseMessage` | - | free dictionary | no |
<!-- end generated -->

## Shared names

<!-- generated: shared-names -->
### Class names that two modules define

| Class name | Modules | Module of the top-level name |
|---|---|---|
| `DetachIntentData` | `core.skill_manager`, `intents.adapt` | `core.skill_manager` |
| `DetachIntentMessage` | `core.skill_manager`, `intents.adapt` | `core.skill_manager` |
| `DetachSkillData` | `core.skill_manager`, `intents.adapt` | `core.skill_manager` |
| `DetachSkillMessage` | `core.skill_manager`, `intents.adapt` | `core.skill_manager` |
| `MycroftSkillHandlerCompleteData` | `core.skill_manager`, `skills` | `core.skill_manager` |
| `MycroftSkillHandlerCompleteMessage` | `core.skill_manager`, `skills` | `core.skill_manager` |
| `MycroftSkillHandlerStartData` | `core.skill_manager`, `skills` | `core.skill_manager` |
| `MycroftSkillHandlerStartMessage` | `core.skill_manager`, `skills` | `core.skill_manager` |
| `MycroftSkillsTrainMessage` | `core.skill_manager`, `intents.padatious` | `core.skill_manager` |
| `MycroftSkillsTrainedMessage` | `core.skill_manager`, `intents.padatious` | `core.skill_manager` |
| `OvosCommonPlaySkillPlayData` | `skills.game`, `skills.ocp` | `skills.game` |
| `OvosCommonPlaySkillPlayMessage` | `skills.game`, `skills.ocp` | `skills.game` |

### Message types with more than one class

| Message type | Classes |
|---|---|
| `detach_intent` | `core.skill_manager.DetachIntentMessage`, `intents.adapt.DetachIntentMessage` |
| `detach_skill` | `core.skill_manager.DetachSkillMessage`, `intents.adapt.DetachSkillMessage` |
| `mycroft.audio.speech.stop` | `audio.playback.MycroftSpeechStopMessage`, `intents.stop.MycroftAudioSpeechStopMessage` |
| `mycroft.skill.handler.complete` | `core.skill_manager.MycroftSkillHandlerCompleteMessage`, `skills.MycroftSkillHandlerCompleteMessage` |
| `mycroft.skill.handler.start` | `core.skill_manager.MycroftSkillHandlerStartMessage`, `skills.MycroftSkillHandlerStartMessage` |
| `mycroft.skills.train` | `core.skill_manager.MycroftSkillsTrainMessage`, `intents.padatious.MycroftSkillsTrainMessage` |
| `mycroft.skills.trained` | `core.skill_manager.MycroftSkillsTrainedMessage`, `intents.padatious.MycroftSkillsTrainedMessage` |
| `ovos.common_query.pong` | `skills.common_query.OvosCommonQueryPongMessage`, `skills.common_query.OvosCommonQueryPongLegacyMessage` |
<!-- end generated -->

## Enums

<!-- generated: enums -->
| Enum | Module | Values | Top level |
|---|---|---|---|
| `OcpMediaState` | `audio.ocp` | `UNKNOWN` = `0`, `NO_MEDIA` = `1`, `LOADING_MEDIA` = `2`, `LOADED_MEDIA` = `3`, `STALLED_MEDIA` = `4`, `BUFFERING_MEDIA` = `5`, `BUFFERED_MEDIA` = `6`, `END_OF_MEDIA` = `7`, `INVALID_MEDIA` = `8` | yes |
| `InstallError` | `core.skill_installer` | `DISABLED` = `'pip disabled in mycroft.conf'`, `PIP_ERROR` = `'error in pip subprocess'`, `BAD_URL` = `'skill url validation failed'`, `NO_PKGS` = `'no packages to install'` | yes |
| `ConverseMode` | `intents.converse` | `ACCEPT_ALL` = `'accept_all'`, `BLACKLIST` = `'blacklist'`, `WHITELIST` = `'whitelist'` | yes |
| `ConverseActivationMode` | `intents.converse` | `ACCEPT_ALL` = `'accept_all'`, `PRIORITY` = `'priority'`, `BLACKLIST` = `'blacklist'`, `WHITELIST` = `'whitelist'` | yes |
| `ConverseErrorCode` | `intents.converse` | `TIMEOUT` = `'timeout'`, `NOT_ELIGIBLE` = `'not_eligible'`, `HANDLER_ERROR` = `'handler_error'`, `KILLED` = `'killed'`, `DONE` = `'done'` | yes |
| `FallbackMode` | `intents.fallbacks` | `ACCEPT_ALL` = `'accept_all'`, `BLACKLIST` = `'blacklist'`, `WHITELIST` = `'whitelist'` | yes |
| `IntentMethod` | `intents.registration` | `KEYWORD` = `'keyword'`, `TEMPLATE` = `'template'` | yes |
| `ListeningState` | `listener.recognizer_loop` | `SLEEPING` = `'sleeping'`, `WAITING_FOR_WAKEWORD` = `'waiting_for_wakeword'`, `CONTINUOUS` = `'continuous'`, `RECORDING` = `'recording'`, `MUTED` = `'muted'`, `DISABLED` = `'disabled'` | yes |
| `UtteranceState` | `session` | `INTENT` = `'intent'`, `RESPONSE` = `'response'` | yes |
| `CQSMatchLevel` | `skills.common_query` | `EXACT` = `1`, `CATEGORY` = `2`, `GENERAL` = `3` | yes |
| `MediaType` | `skills.ocp` | `GENERIC` = `'generic'`, `AUDIO` = `'audio'`, `MUSIC` = `'music'`, `VIDEO` = `'video'`, `SILENCE` = `'silence'`, `PODCAST` = `'podcast'`, `RADIO` = `'radio'`, `NEWS` = `'news'`, `AD` = `'advertisement'`, `ANNOUNCEMENT` = `'announcement'`, `COMMUNICATION` = `'communication'`, `ALARM` = `'alarm'`, `TIMER` = `'timer'`, `NOTIFICATION` = `'notification'`, `OTHER` = `'other'`, `GAME` = `'game'` | yes |
| `MediaState` | `skills.ocp` | `IDLE` = `'idle'`, `LOADING` = `'loading'`, `PLAYING` = `'playing'`, `PAUSED` = `'paused'`, `STOPPED` = `'stopped'`, `END_OF_STREAM` = `'eos'`, `BUFFERING` = `'buffering'`, `ERROR` = `'error'` | as `OcpPlaybackState` |
| `MatchConfidence` | `skills.ocp` | `EXACT` = `1.0`, `VERY_HIGH` = `0.9`, `HIGH` = `0.8`, `AVERAGE` = `0.5`, `LOW` = `0.3`, `NO_MATCH` = `0.0` | yes |
| `PlaybackType` | `skills.ocp` | `VIDEO` = `'video'`, `AUDIO` = `'audio'`, `WEBVIEW` = `'webview'`, `SKILL` = `'skill'` | yes |
| `PlaybackMode` | `skills.ocp` | `NORMAL` = `'normal'`, `LOOP` = `'loop'`, `SHUFFLE` = `'shuffle'`, `SINGLE_LOOP` = `'single_loop'` | yes |
| `PlayerState` | `skills.ocp` | `STOPPED` = `'stopped'`, `PLAYING` = `'playing'`, `PAUSED` = `'paused'`, `LOADING` = `'loading'`, `BUFFERING` = `'buffering'` | yes |
| `LoopState` | `skills.ocp` | `NONE` = `'none'`, `PLAYLIST` = `'playlist'`, `TRACK` = `'track'` | yes |
| `TrackState` | `skills.ocp` | `QUEUED` = `'queued'`, `PLAYING` = `'playing'`, `PAUSED` = `'paused'`, `STOPPED` = `'stopped'`, `ERROR` = `'error'`, `BUFFERING` = `'buffering'` | yes |
<!-- end generated -->

---
[← Skill manager](skill-manager.md) · [Home](index.md)
