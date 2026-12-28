import displayio
import gc


class WmoIcon(displayio.TileGrid):
    def __init__(self, code, is_day, size):
        defin = wmo_icons[code]
        self._description = defin["description"]
        self._icon_num = defin["icon"]
        self._code = code
        self._is_day = is_day
        self._size = size

        self._bitmap = displayio.OnDiskBitmap(self.path)
        self._bitmap.pixel_shader.make_transparent(0)

        super().__init__(self._bitmap, pixel_shader=self._bitmap.pixel_shader)

    def release(self):
        self._bitmap = None
        gc.collect()
        # in CP 11 and up, this is bitmap.deinit()

    @property
    def path(self):
        day_night = "d" if self._is_day else "n"
        if self._size == "1":
            return f"/icons/{self._icon_num}{day_night}.bmp"
        else:
            return f"/icons/{self._icon_num}{day_night}@{self._size}x.bmp"

#  file name format is:
#  /icons/<code><d|n><size>.bmp
#  we need a method icon_name(wmo_code, is_day, size)
#  note that: size=1 maps to <size>=""
#             size=2 maps to <size>="2x"
#             size=4 maps to <size>="4x"
wmo_icons = {
	"0":{
        "description": "Sunny",
        "icon": "01"
	},
	"1":{
        "description":"Mainly Sunny",
        "icon": "01"
	},
	"2":{
        "description":"Partly Cloudy",
        "icon": "02"
	},
	"3":{
        "description":"Cloudy",
        "icon": "03"
	},
	"45":{
        "description":"Foggy",
        "icon": "50"
	},
	"48":{
        "description":"Rime Fog",
        "icon": "50"
	},
	"51":{
        "description":"Light Drizzle",
        "icon": "09"
	},
	"53":{
        "description":"Drizzle",
        "icon": "09"
	},
	"55":{
        "description":"Heavy Drizzle",
        "icon": "09"
	},
	"56":{
        "description":"Light Freezing Drizzle",
        "icon": "09"
	},
	"57":{
        "description":"Freezing Drizzle",
        "icon": "09"
	},
	"61":{
        "description":"Light Rain",
        "icon": "10"
	},
	"63":{
        "description":"Rain",
        "icon": "10"
	},
	"65":{
        "description":"Heavy Rain",
        "icon": "10"
	},
	"66":{
        "description":"Light Freezing Rain",
        "icon": "10"
	},
	"67":{
        "description":"Freezing Rain",
        "icon": "10"
	},
	"71":{
        "description":"Light Snow",
        "icon": "13"
	},
	"73":{
        "description":"Snow",
        "icon": "13"
	},
	"75":{
        "description":"Heavy Snow",
        "icon": "13"
	},
	"77":{
        "description":"Snow Grains",
        "icon": "13"
	},
	"80":{
        "description":"Light Showers",
        "icon": "09"
	},
	"81":{
        "description":"Showers",
        "icon": "09"
	},
	"82":{
        "description":"Heavy Showers",
        "icon": "09"
	},
	"85":{
        "description":"Light Snow Showers",
        "icon": "13"
	},
	"86":{
        "description":"Snow Showers",
        "icon": "13"
	},
	"95":{
        "description":"Thunderstorm",
        "icon": "11"
	},
	"96":{
        "description":"Light Thunderstorms With Hail",
        "icon": "11"
	},
	"99":{
        "description":"Thunderstorm With Hail",
        "icon": "11"
	}
}
