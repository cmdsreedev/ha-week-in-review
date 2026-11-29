"""Config flow for Week in Review."""
from __future__ import annotations

import voluptuous as vol
from homeassistant import config_entries
from homeassistant.core import callback
from homeassistant.helpers import selector

from .const import (
    CONF_EXCLUDE_DOMAINS,
    CONF_MIN_CHANGES,
    CONF_SCAN_INTERVAL,
    DEFAULT_EXCLUDE_DOMAINS,
    DEFAULT_MIN_CHANGES,
    DOMAIN,
)


class WeekInReviewConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
    """Handle a config flow."""

    VERSION = 1

    @staticmethod
    def _schema():
        """Build a frontend-serializable setup schema."""
        return vol.Schema({
            vol.Required(CONF_SCAN_INTERVAL, default=6): vol.All(vol.Coerce(int), vol.Range(min=1, max=24)),
            vol.Required(CONF_MIN_CHANGES, default=DEFAULT_MIN_CHANGES): vol.All(vol.Coerce(int), vol.Range(min=1, max=100)),
            vol.Required(CONF_EXCLUDE_DOMAINS, default=DEFAULT_EXCLUDE_DOMAINS): selector.SelectSelector(
                selector.SelectSelectorConfig(
                    options=DEFAULT_EXCLUDE_DOMAINS,
                    multiple=True,
                    mode=selector.SelectSelectorMode.DROPDOWN,
                )
            ),
        })

    async def async_step_user(self, user_input=None):
        """Configure the summary."""
        if self._async_current_entries():
            return self.async_abort(reason="single_instance_allowed")
        if user_input is not None:
            return self.async_create_entry(title="Week in Review", data=user_input)
        return self.async_show_form(
            step_id="user",
            data_schema=self._schema(),
        )

    @staticmethod
    @callback
    def async_get_options_flow(config_entry):
        return WeekInReviewOptionsFlow()


class WeekInReviewOptionsFlow(config_entries.OptionsFlow):
    """Options flow."""

    async def async_step_init(self, user_input=None):
        if user_input is not None:
            return self.async_create_entry(title="", data=user_input)
        return self.async_show_form(step_id="init", data_schema=WeekInReviewConfigFlow._schema())
