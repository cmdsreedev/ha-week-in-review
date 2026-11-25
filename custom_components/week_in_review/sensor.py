"""Summary sensors."""
from __future__ import annotations

from homeassistant.components.sensor import SensorEntity, SensorStateClass
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .const import DOMAIN


async def async_setup_entry(hass, entry, async_add_entities):
    coordinator = hass.data[DOMAIN][entry.entry_id]
    async_add_entities([
        WeekReviewSensor(coordinator, entry, "entities_changed", "Entities changed", "mdi:home-analytics", SensorStateClass.MEASUREMENT),
        WeekReviewSensor(coordinator, entry, "state_changes", "State changes", "mdi:swap-horizontal", SensorStateClass.MEASUREMENT),
        WeekReviewSensor(coordinator, entry, "most_active", "Most active entities", "mdi:format-list-numbered", None),
    ])


class WeekReviewSensor(CoordinatorEntity, SensorEntity):
    """Expose one weekly history metric."""

    _attr_has_entity_name = True

    def __init__(self, coordinator, entry, key, name, icon, state_class):
        super().__init__(coordinator)
        self._key = key
        self._attr_unique_id = f"{entry.entry_id}_{key}"
        self._attr_name = name
        self._attr_icon = icon
        self._attr_state_class = state_class

    @property
    def native_value(self):
        if self._key == "most_active":
            return len(self.coordinator.data.get(self._key, {}))
        return self.coordinator.data.get(self._key)

    @property
    def extra_state_attributes(self):
        data = self.coordinator.data
        attrs = {"period_start": data.get("period_start"), "period_end": data.get("period_end"), "entities_scanned": data.get("entities_scanned"), "truncated": data.get("truncated")}
        if self._key == "most_active":
            attrs["ranked_entity_changes"] = data.get("most_active", {})
        return attrs
