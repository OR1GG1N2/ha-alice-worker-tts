"""Russian speech for Home Assistant Assist."""
import asyncio

import aiohttp

from homeassistant.components.tts import TextToSpeechEntity, Voice
from homeassistant.core import callback
from homeassistant.exceptions import HomeAssistantError
from homeassistant.helpers.aiohttp_client import async_get_clientsession

LABELS = {
    "shitova.us": "Алиса", "ermil": "Ермил", "zahar": "Захар",
    "jane": "Джейн", "alyss": "Алисса", "omazh": "Омаж", "oksana": "Оксана",
}


async def async_setup_entry(hass, entry, async_add_entities):
    async_add_entities([AliceSpeech(entry)])


class AliceSpeech(TextToSpeechEntity):
    _attr_name = "Alice Worker"
    _attr_default_language = "ru-RU"
    _attr_supported_languages = ["ru-RU"]
    _attr_supported_options = ["voice"]
    _attr_default_options = {"voice": "shitova.us"}

    def __init__(self, entry):
        self._attr_unique_id = entry.entry_id
        self._data = entry.data

    @callback
    def async_get_supported_voices(self, language):
        return [Voice(voice_id=v, name=LABELS.get(v, v)) for v in self._data["voices"]]

    async def async_get_tts_audio(self, message, language, options):
        voice = (options or {}).get("voice") or "shitova.us"
        try:
            async with async_get_clientsession(self.hass).post(
                self._data["url"] + "/tts",
                headers={"Authorization": "Bearer " + self._data["api_key"]},
                json={"text": message, "voice": voice},
                timeout=aiohttp.ClientTimeout(total=55), allow_redirects=False,
            ) as response:
                if response.status != 200:
                    raise HomeAssistantError(f"Alice Worker HTTP {response.status}")
                audio = await response.read()
                if response.content_type != "audio/ogg" or not audio.startswith(b"OggS"):
                    raise HomeAssistantError("Alice Worker returned invalid Ogg audio")
                return "ogg", audio
        except (aiohttp.ClientError, asyncio.TimeoutError) as err:
            raise HomeAssistantError("Alice Worker connection failed") from err
