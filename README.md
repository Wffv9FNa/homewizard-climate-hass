# HomeWizard Climate - HEATERFAN Fork

Fork of [giuseppe99barchetta/homewizard-climate-hass](https://github.com/giuseppe99barchetta/homewizard-climate-hass) with added support for the **HEATERFAN** device type.

## What this fork adds

The upstream integration supports Fan, IR Panel, Glass Panel Heater, and other HomeWizard Climate devices - but the HEATERFAN (combined heater + fan) device type was not handled correctly. This fork was created to support the **Princess 347000 Smart Heating and Cooling Tower** and adds proper HEATERFAN support:

- **Temperature control** - current temperature reading and target temperature setting
- **Integer fan speeds** - speeds 1-10 (cool mode) or 1-4 (heat mode), sent as integers via WebSocket
- **Swing mode** - oscillation control
- **Preset modes** - normal, sleep, natural
- **HVAC modes** - heat, cool, off

### Technical details

The HEATERFAN differs from other device types in a few ways:

| Feature | Other devices | HEATERFAN |
|---------|--------------|-----------|
| Fan speed key | `speed` (low/med/high) | `fan_speed` (integer 1-10) |
| Oscillation key | `oscillation` | `oscillate` |
| HVAC modes | Device-specific | Generic heat/cool/off |
| Fan speed range | 3 levels | 1-4 (heat) or 1-10 (cool) |

All changes are backwards-compatible - existing device types are unaffected.

## Requirements

Version 1.3.0 requires Home Assistant **2026.12.0** or newer.

## Changes in 1.3.0

- **Home Assistant 2027.11 deprecation fix** - the climate entity now uses Home Assistant's `native_` temperature properties, removing the deprecation warnings for properties that stop working in Home Assistant 2027.11.
- **HEATERFAN startup fix** - reading the fan mode before the first device state arrives no longer raises `ValueError: invalid literal for int() with base 10: 'low'`. The fan mode is reported as unknown until a speed from 1 to 10 arrives.

## Installation

1. Install [HACS](https://hacs.xyz/) if you haven't already.
2. In HACS, go to **Integrations** -> **Custom repositories**.
3. Add this repository URL and install.
4. Restart Home Assistant.
5. Add the integration from **Settings -> Devices & Services** with your HomeWizard credentials.

## Running the tests

The tests run inside the Home Assistant image, so no local Python environment is needed. Run the command from PowerShell at the repository root with Docker Desktop running, because Git Bash rewrites the `-w /work` argument and Docker then rejects it:

```powershell
docker run --rm --entrypoint sh -v "${PWD}:/work" -w /work homeassistant/home-assistant:2026.12.2 -c "pip install -q --root-user-action=ignore pytest && python -m pytest tests -q"
```

Expected result: `25 passed`. The tests use a fake websocket and open no network connection.

## Credits

Based on the fork by [giuseppe99barchetta](https://github.com/giuseppe99barchetta/homewizard-climate-hass), which is itself a fork of the original integration by [dennis1804](https://github.com/dennis1804/homewizard-climate-hass). All credit for the core integration, WebSocket protocol implementation, and support for other device types belongs to the original authors.
