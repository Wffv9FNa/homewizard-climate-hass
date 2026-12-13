"""Baseline tests pinning the current HEATERFAN climate entity behaviour."""
from homeassistant.components.climate import (
    PRESET_SLEEP,
    SWING_HORIZONTAL,
    SWING_OFF,
    HVACMode,
)

from custom_components.homewizard_climate.homewizard_climate_ws.model.climate_device import (
    HomeWizardClimateDeviceType,
)

from .conftest import make_entity

HEATERFAN = HomeWizardClimateDeviceType.HEATERFAN


def test_heaterfan_capabilities():
    entity = make_entity(HEATERFAN)
    assert entity.hvac_modes == [HVACMode.HEAT, HVACMode.COOL, HVACMode.OFF]
    assert entity.fan_modes == [str(i) for i in range(1, 11)]
    assert entity.preset_modes == ["normal", PRESET_SLEEP, "natural"]
    assert entity.swing_modes == [SWING_HORIZONTAL, SWING_OFF]
    assert int(entity.supported_features) == 441


def test_heaterfan_temperature_range():
    entity = make_entity(HEATERFAN)
    assert (entity.min_temp, entity.max_temp, entity.target_temperature_step) == (14, 30, 1)


def test_heaterfan_hvac_mode():
    assert make_entity(HEATERFAN, power_on=False).hvac_mode == HVACMode.OFF
    assert make_entity(HEATERFAN, power_on=True, heater=True).hvac_mode == HVACMode.HEAT
    assert make_entity(HEATERFAN, power_on=True, heater=False).hvac_mode == HVACMode.COOL


def test_unique_id_is_type_and_identifier():
    assert make_entity(HEATERFAN).unique_id == f"{HEATERFAN}_abc123"
