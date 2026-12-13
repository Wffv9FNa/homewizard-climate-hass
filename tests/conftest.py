"""Shared helpers for the HomeWizard Climate tests."""
import dataclasses
from types import SimpleNamespace

from homeassistant.util.unit_system import METRIC_SYSTEM

from custom_components.homewizard_climate.climate import HomeWizardClimateEntity
from custom_components.homewizard_climate.homewizard_climate_ws.model.climate_device import (
    HomeWizardClimateDeviceType,
)
from custom_components.homewizard_climate.homewizard_climate_ws.model.climate_device_state import (
    default_state,
)


def fake_hass() -> SimpleNamespace:
    """Return the minimal hass stand-in the climate entity reads."""
    return SimpleNamespace(config=SimpleNamespace(units=METRIC_SYSTEM))


def make_entity(
    device_type: HomeWizardClimateDeviceType, **state_overrides
) -> HomeWizardClimateEntity:
    """Build an entity on a fake websocket; no network connection is opened."""
    ws = SimpleNamespace(
        device=SimpleNamespace(
            type=device_type, identifier="abc123", name="Heater Fan"
        ),
        last_state=dataclasses.replace(default_state(), **state_overrides),
        set_on_state_change=lambda callback: None,
    )
    return HomeWizardClimateEntity(ws, fake_hass())
