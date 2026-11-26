"""Week in Review integration."""
from __future__ import annotations

from datetime import timedelta
import logging

from homeassistant.core import HomeAssistant
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator
from homeassistant.util import dt as dt_util
from homeassistant.helpers import entity_registry as er
from homeassistant.components.recorder import history
from homeassistant.helpers.recorder import get_instance

from .const import CONF_EXCLUDE_DOMAINS, CONF_MIN_CHANGES, CONF_SCAN_INTERVAL, DEFAULT_EXCLUDE_DOMAINS, DEFAULT_MIN_CHANGES, DOMAIN

_LOGGER = logging.getLogger(__name__)


async def async_setup(hass: HomeAssistant, config: dict) -> bool:
    """Set up the integration from config entry only."""
    return True


async def async_setup_entry(hass: HomeAssistant, entry) -> bool:
    """Set up a configured Week in Review entry."""
    options = {**entry.data, **entry.options}
    excludes = set(options.get(CONF_EXCLUDE_DOMAINS, DEFAULT_EXCLUDE_DOMAINS))
    min_changes = int(options.get(CONF_MIN_CHANGES, DEFAULT_MIN_CHANGES))

    async def async_update_data():
        end = dt_util.utcnow()
        start = end - timedelta(days=7)
        registry = er.async_get(hass)
        eligible_ids = [
            item.entity_id for item in registry.entities.values()
            if item.platform != DOMAIN and item.entity_id.partition(".")[0] not in excludes
            and not item.disabled_by
        ]
        # Bound recorder work for unusually large instances; deterministic ordering
        # makes the same subset eligible on every refresh.
        entity_ids = sorted(eligible_ids)[:5000]
        if entity_ids:
            recorder = get_instance(hass)
            states_by_entity = await recorder.async_add_executor_job(
                history.get_significant_states,
                hass,
                start,
                end,
                entity_ids,
                None,
                True,
                False,
                True,
                True,
            )
        else:
            states_by_entity = {}
        counts = {entity_id: max(0, len(states) - 1) for entity_id, states in states_by_entity.items()}
        counts = {entity_id: count for entity_id, count in counts.items() if count}
        qualified = {entity_id: count for entity_id, count in counts.items() if count >= min_changes}
        return {
            "entities_changed": len(qualified),
            "state_changes": sum(counts.values()),
            "most_active": dict(sorted(counts.items(), key=lambda pair: (-pair[1], pair[0]))[:10]),
            "period_start": start.isoformat(),
            "period_end": end.isoformat(),
            "entities_scanned": len(entity_ids),
            "truncated": len(eligible_ids) > len(entity_ids),
        }

    scan_hours = int(options.get(CONF_SCAN_INTERVAL, 6))
    coordinator = DataUpdateCoordinator(
        hass,
        _LOGGER,
        config_entry=entry,
        name=DOMAIN,
        update_interval=timedelta(hours=scan_hours),
        update_method=async_update_data,
    )
    await coordinator.async_config_entry_first_refresh()
    hass.data.setdefault(DOMAIN, {})[entry.entry_id] = coordinator
    await hass.config_entries.async_forward_entry_setups(entry, ["sensor"])
    entry.async_on_unload(entry.add_update_listener(_async_update_listener))
    return True


async def _async_update_listener(hass: HomeAssistant, entry) -> None:
    await hass.config_entries.async_reload(entry.entry_id)


async def async_unload_entry(hass: HomeAssistant, entry) -> bool:
    """Unload a config entry."""
    if unload_ok := await hass.config_entries.async_unload_platforms(entry, ["sensor"]):
        hass.data[DOMAIN].pop(entry.entry_id)
    return unload_ok
