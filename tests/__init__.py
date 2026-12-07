"""Tests for the HP Printers integration."""

from typing import Any

from homeassistant.core import HomeAssistant
from homeassistant.helpers.device_registry import DeviceInfo
from pytest_homeassistant_custom_component.common import MockConfigEntry


async def setup_integration(hass: HomeAssistant, entry: MockConfigEntry) -> None:
    """Add a config entry to hass and set it up.

    Deliberately a plain helper rather than a fixture. As a fixture it would
    be ordered against the mocks by the test signature, and a test that
    listed it before the client patch would run setup against the real
    client and open a socket. Called from the test body, every mock is
    already in place. This mirrors homeassistant/tests/components/brother.
    """
    entry.add_to_hass(hass)
    await hass.config_entries.async_setup(entry.entry_id)
    await hass.async_block_till_done()


def device_info_value(device_info: DeviceInfo, name: str) -> Any:
    """Return a field of a device info, or None when it is not set.

    `DeviceInfo` is a TypedDict up to Home Assistant 2026.10 and a dataclass
    from 2026.11, which deprecates reading it like a mapping in 2026.12.
    Reading it here keeps the tests warning-free on the pinned version and
    on current releases.
    """
    if isinstance(device_info, dict):
        return device_info.get(name)
    return device_info.as_dict().get(name)
