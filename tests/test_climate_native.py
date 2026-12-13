"""Tests for the native_ climate temperature properties (HA 2027.11)."""
import importlib
import logging

from homeassistant.const import UnitOfTemperature

from custom_components.homewizard_climate import climate as climate_module
from custom_components.homewizard_climate.climate import HomeWizardClimateEntity
from custom_components.homewizard_climate.homewizard_climate_ws.model.climate_device import (
    HomeWizardClimateDeviceType,
)

from .conftest import fake_hass, make_entity

HEATERFAN = HomeWizardClimateDeviceType.HEATERFAN

DEPRECATED = ("temperature_unit", "current_temperature", "target_temperature",
              "target_temperature_high", "target_temperature_low")


def test_no_deprecated_members_defined():
    assert [name for name in DEPRECATED if name in vars(HomeWizardClimateEntity)] == []


def test_heaterfan_native_temperatures():
    entity = make_entity(HEATERFAN, current_temperature=25, target_temperature=30)
    assert entity.native_temperature_unit == UnitOfTemperature.CELSIUS
    assert entity.native_current_temperature == 25
    assert entity.native_target_temperature == 30


def test_heaterfan_state_attributes_unchanged():
    entity = make_entity(
        HEATERFAN, current_temperature=25, target_temperature=30, fan_speed=3
    )
    entity.hass = fake_hass()
    attrs = entity.state_attributes
    assert attrs["current_temperature"] == 25
    assert attrs["temperature"] == 30
    assert "target_temp_high" not in attrs and "target_temp_low" not in attrs
    caps = entity.capability_attributes
    assert (caps["min_temp"], caps["max_temp"]) == (14, 30)


def test_fan_has_no_current_temperature():
    assert make_entity(HomeWizardClimateDeviceType.FAN).native_current_temperature is None


def test_import_logs_no_deprecation(caplog):
    # Keep last: reloading rebinds the module's class.
    with caplog.at_level(logging.WARNING):
        importlib.reload(climate_module)
    assert "deprecated" not in caplog.text
