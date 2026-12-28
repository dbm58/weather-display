# Weather Display

Display current conditions, forecast, etc. on a CircuitPython device.

Currently supports the PyPortal

Uses Open-Meteo for forecast data:
https://open-meteo.com/en/docs/gfs-api

https://gist.github.com/stellasphere/9490c195ed2b53c707087c8c2db4ec0c is a mapping of the WMO weather codes to the OpenWeatherMap icons.  Use this to create a script to download the icons and change their names.

github url:  https://github.com/dbm58/weather-display

use `storage.erase_filesystem()` to clean the disk

use `palette.make_transparent(0)` to set the background (BLACK) to the transparent color

Set-ExecutionPolicy -ExecutionPolicy Unrestricted -Scope Process

./g.ps1 -JsonSource ./icons.1x.json
