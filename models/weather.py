from dataclasses import dataclass
from datetime import datetime
from typing import Dict, List


@dataclass
class SensorDefinition:
    """Definition of a Meteobridge sensor"""
    sensor_id: str
    selector: str
    field_name: str
    
    def __post_init__(self):
        """Validate sensor definition"""
        if not self.sensor_id or not self.field_name:
            raise ValueError("sensor_id and field_name are required")


@dataclass
class WeatherReading:
    """Weather data reading with timestamp"""
    timestamp: datetime
    readings: Dict[str, str]
    station_tag: str
    
    def __repr__(self) -> str:
        return f"WeatherReading(timestamp={self.timestamp}, fields={len(self.readings)})"


# Sensor definitions
SENSOR_DEFINITIONS: List[SensorDefinition] = [
    SensorDefinition("th0temp", "act", "current_outside_temp"),
    SensorDefinition("th0hum", "act", "current_outside_humidity"),
    SensorDefinition("th0dew", "act", "current_dew_point"),
    SensorDefinition("th0heatindex", "act", "current_heat_index"),
    SensorDefinition("th0wetbulb", "act", "current_wet_bulb"),
    SensorDefinition("thb0press", "act", "current_pressure"),
    SensorDefinition("thb0seapress", "act", "current_sea_level_pressure"),
    SensorDefinition("wind0wind", "act", "current_wind_speed"),
    SensorDefinition("wind0dir", "act=endir", "current_wind_cardinal"),
    SensorDefinition("wind0dir", "act", "current_wind_direction"),
    SensorDefinition("wind0maxdir", "act", "max_wind_direction"),
    SensorDefinition("wind0chill", "act", "current_wind_chill"),
    SensorDefinition("rain0rate", "act", "current_rain_rate"),
    SensorDefinition("rain0total", "act", "total_rain"),
]