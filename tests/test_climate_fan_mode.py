"""Fan mode tests for the HomeWizard Climate entity."""
import pytest
from homeassistant.components.climate import FAN_HIGH, FAN_LOW, FAN_MEDIUM

from custom_components.homewizard_climate.homewizard_climate_ws.model.climate_device import (
    HomeWizardClimateDeviceType,
)

from .conftest import make_entity

HEATERFAN = HomeWizardClimateDeviceType.HEATERFAN


def test_heaterfan_fan_mode_before_first_state():
    assert make_entity(HEATERFAN).fan_mode is None  # default_state() has fan_speed='low'


@pytest.mark.parametrize(("fan_speed", "expected"), [
    (3, "3"), ("7", "7"), (10, "10"), (3.0, "3"), ("3.0", "3"),
    (0, None), (11, None), (None, None), ("low", None), ("", None), (2.5, None),
])
def test_heaterfan_fan_mode_values(fan_speed, expected):
    assert make_entity(HEATERFAN, fan_speed=fan_speed).fan_mode == expected


@pytest.mark.parametrize(("fan_speed", "expected"), [
    ("low", FAN_LOW), ("med", FAN_MEDIUM), ("high", FAN_HIGH),
])
def test_other_devices_fan_mode_unchanged(fan_speed, expected):
    entity = make_entity(HomeWizardClimateDeviceType.DEHUMIDIFIER, fan_speed=fan_speed)
    assert entity.fan_mode == expected


def test_fan_device_uses_speed_field():
    assert make_entity(HomeWizardClimateDeviceType.FAN, speed=2).fan_mode == FAN_MEDIUM
