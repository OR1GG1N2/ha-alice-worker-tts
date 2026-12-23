"""Configure the HTTPS endpoint and private access key."""
import asyncio

import aiohttp
import voluptuous as vol
from yarl import URL

from homeassistant import config_entries
from homeassistant.helpers.aiohttp_client import async_get_clientsession
from homeassistant.helpers.selector import TextSelector, TextSelectorConfig, TextSelectorType

from . import DOMAIN


class AliceFlow(config_entries.ConfigFlow, domain=DOMAIN):
    VERSION = 1

    async def async_step_user(self, user_input=None):
        errors = {}
        if user_input is not None:
            key = user_input["api_key"].strip()
            try:
                url = URL(user_input["url"].strip())
                if (url.scheme != "https" or not url.host or url.user is not None
                        or url.path != "/" or url.query_string or url.fragment):
                    raise ValueError
                base = str(url.origin())
                await self.async_set_unique_id(base)
                self._abort_if_unique_id_configured()
                async with async_get_clientsession(self.hass).get(
                    base + "/health", headers={"Authorization": f"Bearer {key}"},
                    timeout=aiohttp.ClientTimeout(total=12), allow_redirects=False,
                ) as response:
                    if response.status == 401:
                        errors["base"] = "invalid_auth"
                    elif response.status == 200 and isinstance(
                        (info := await response.json()), dict
                    ) and info.get("ok") and info.get("voices"):
                        return self.async_create_entry(
                            title="Alice Worker TTS",
                            data={"url": base, "api_key": key, "voices": info["voices"]},
                        )
                    else:
                        errors["base"] = "cannot_connect"
            except (ValueError, aiohttp.ClientError, asyncio.TimeoutError):
                errors["base"] = "cannot_connect"

        return self.async_show_form(
            step_id="user", errors=errors,
            data_schema=vol.Schema({
                vol.Required("url"): str,
                vol.Required("api_key"): TextSelector(
                    TextSelectorConfig(type=TextSelectorType.PASSWORD)
                ),
            }),
        )
