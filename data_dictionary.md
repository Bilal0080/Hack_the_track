# 🏁 Hack the Track - Data Dictionary

## 📊 Overview

This document describes the structure and meaning of all data files in the Hack the Track dataset. The dataset contains simulated racing telemetry, lap times, and configuration data from Toyota racing events.

---

## 📋 File Structure

hack_the_track_data/
├── laps_time/
│ ├── lap_summary.csv # Lap-by-lap performance data
│ └── sector_times.csv # Detailed sector timing data
├── telemetry/
│ ├── race1_telemetry.csv # Race 1: Dry conditions telemetry
│ └── race2_telemetry.csv # Race 2: Wet conditions telemetry
├── car_setups/
│ └── car_configurations.json # Vehicle setup parameters
├── race_info/
│ ├── circuit_details.json # Track information
│ └── weather_conditions.csv # Environmental conditions
└── documentation/
└── data_dictionary.md # This fileD:\track\
├── documentation/
│   └── data_dictionary.md     ✅ # Complete data documentation
├── laps_time/
│   ├── lap_summary.csv
│   └── sector_times.csv
├── telemetry/
│   ├── race1_telemetry.csv
│   └── race2_telemetry.csv
├── car_setups/
│   └── car_configurations.json
└── race_info/
    ├── circuit_details.json
    └── weather_conditions.csv


---

## 🏎️ Lap Times Data

### `laps_time/lap_summary.csv`

**Description:** Contains lap-by-lap performance data for all cars and drivers.

| Field | Type | Description | Example |
|-------|------|-------------|---------|
| `lap_id` | String | Unique identifier for each lap | `LAP_001` |
| `car_id` | String | Vehicle identifier | `TOY_01` |
| `driver_id` | String | Driver identifier | `DRV_ALO` |
| `driver_name` | String | Full driver name | `Fernando Alonso` |
| `lap_number` | Integer | Lap number in the race | `12` |
| `lap_time` | Float | Total lap time in seconds | `87.456` |
| `sector_1_time` | Float | Time for sector 1 in seconds | `28.123` |
| `sector_2_time` | Float | Time for sector 2 in seconds | `29.456` |
| `sector_3_time` | Float | Time for sector 3 in seconds | `29.877` |
| `compound` | String | Tire compound type | `SOFT`, `MEDIUM`, `HARD` |
| `tyre_age` | Integer | Number of laps on current tires | `8` |
| `fuel_at_start` | Float | Fuel load at lap start (kg) | `45.2` |
| `pit_stop_this_lap` | Boolean | Whether pit stop occurred this lap | `1` or `0` |
| `position` | Integer | Race position at lap end | `1` |
| `interval_to_leader` | Float | Time gap to race leader (seconds) | `2.5` |

### `laps_time/sector_times.csv`

**Description:** Detailed timing data for individual track sectors.

| Field | Type | Description | Example |
|-------|------|-------------|---------|
| `sector_id` | String | Unique sector identifier | `SEC_0001` |
| `lap_id` | String | Reference to parent lap | `LAP_001` |
| `car_id` | String | Vehicle identifier | `TOY_01` |
| `driver_id` | String | Driver identifier | `DRV_ALO` |
| `lap_number` | Integer | Lap number | `12` |
| `sector_number` | Integer | Sector number (1-3) | `2` |
| `sector_time` | Float | Sector time in seconds | `29.456` |
| `sector_mini_sectors` | Integer | Number of subsections in sector | `3` |
| `start_time` | Float | Time from lap start to sector start | `28.123` |
| `end_time` | Float | Time from lap start to sector end | `57.579` |

---

## 📡 Telemetry Data

### Common Telemetry Fields (Both Races)

**Description:** High-frequency vehicle sensor data sampled at 20Hz (50ms intervals).

| Field | Type | Description | Range/Units |
|-------|------|-------------|-------------|
| `timestamp` | DateTime | Precise data timestamp | `2024-03-15 14:23:45.123` |
| `car_id` | String | Vehicle identifier | `TOY_01`, `TOY_02` |
| `driver_id` | String | Driver identifier | `DRV_ALO`, `DRV_SAI` |
| `session_id` | String | Race session identifier | `RACE_001`, `RACE_002` |
| `lap_number` | Integer | Current lap number | `1-20` |
| `session_time` | Float | Time since session start (seconds) | `1245.67` |
| `position_x` | Float | X-coordinate on track | Meters |
| `position_y` | Float | Y-coordinate on track | Meters |
| `speed_kmh` | Float | Vehicle speed | km/h |
| `throttle` | Float | Throttle pedal position | `0.0-1.0` (0-100%) |
| `brake` | Float | Brake pedal position | `0.0-1.0` (0-100%) |
| `steering_angle` | Float | Steering wheel angle | Radians |
| `engine_rpm` | Integer | Engine revolutions per minute | `8000-13000` |
| `gear` | Integer | Current gear | `1-8` |
| `drs_status` | Boolean | DRS active status | `1` = Active, `0` = Inactive |
| `ers_deploy_mode` | Integer | ERS deployment mode | `0-2` (None/Medium/Aggressive) |
| `ers_energy_remaining` | Float | Remaining ERS energy | `0-100` (%) |
| `brake_temp_front_left` | Float | Front left brake temperature | °C |
| `brake_temp_front_right` | Float | Front right brake temperature | °C |
| `tyre_pressure_front_left` | Float | Front left tire pressure | PSI |
| `tyre_pressure_front_right` | Float | Front right tire pressure | PSI |
| `tyre_temp_surface_front_left` | Float | Front left tire surface temperature | °C |
| `tyre_temp_surface_front_right` | Float | Front right tire surface temperature | °C |
| `g_force_lateral` | Float | Lateral G-force | G (positive = right, negative = left) |
| `g_force_longitudinal` | Float | Longitudinal G-force | G (positive = acceleration, negative = braking) |
| `fuel_remaining` | Float | Remaining fuel | kg |
| `track_temperature` | Float | Track surface temperature | °C |
| `air_temperature` | Float | Ambient air temperature | °C |
| `rain_level` | Float | Rain intensity | `0.0-1.0` (0 = dry, 1 = heavy rain) |

### Race 1 Specific (Dry Conditions)

**File:** `telemetry/race1_telemetry.csv`

**Characteristics:**
- Dry track conditions
- Higher speeds and more aggressive driving
- Hotter track temperatures
- DRS enabled on straights
- Slick tire compounds

### Race 2 Specific (Wet Conditions)

**File:** `telemetry/race2_telemetry.csv`

**Additional Fields:**

| Field | Type | Description | Example |
|-------|------|-------------|---------|
| `tyre_compound` | String | Wet weather tire compound | `INTERMEDIATE` |
| `visibility_level` | Float | Track visibility level | `0.0-1.0` (1 = clear) |
| `track_condition` | String | Track surface condition | `WET` |

**Characteristics:**
- Wet track conditions
- Lower speeds and conservative driving
- Cooler temperatures
- DRS disabled for safety
- Intermediate tire compounds
- Reduced visibility

---

## ⚙️ Car Setup Data

### `car_setups/car_configurations.json`

**Description:** Vehicle configuration and strategy parameters.

```json
{
  "car_id": "TOY_01",
  "race_id": "RACE_001",
  "driver_id": "DRV_ALO",
  "setup_parameters": {
    "front_wing": 11,           // Front wing angle (1-15)
    "rear_wing": 9,             // Rear wing angle (1-15)
    "diffuser_setting": 5,      // Diffuser configuration (1-8)
    "suspension_front": 6,      // Front suspension stiffness (1-10)
    "suspension_rear": 7,       // Rear suspension stiffness (1-10)
    "brake_balance": 57,        // Brake bias front/rear (45-65%)
    "ers_deployment": "AGGRESSIVE", // ERS strategy
    "fuel_load_start": 110      // Starting fuel load (kg)
  },
  "tyre_strategy": {
    "starting_compound": "SOFT",    // Starting tire type
    "stint_1_laps": 8,              // Laps on first stint
    "stint_2_compound": "MEDIUM",   // Second stint tire type
    "stint_2_laps": 12              // Laps on second stint
  }
}
    
    {
  "circuit_id": "CIRC_01",
  "circuit_name": "Suzuka International Racing Course",
  "country": "Japan",
  "track_length_km": 5.807,           // Circuit length in kilometers
  "corners": 18,                      // Number of corners
  "lap_record": 85.881,               // Official lap record (seconds)
  "drs_zones": 2,                     // Number of DRS zones
  "elevation_changes": 40.2,          // Total elevation change (meters)
  "race_id": "RACE_001"               // Associated race
}
## 💾 Save this file:

Create a `documentation` folder and save the data dictionary:

```python
import os

# Create documentation directory
os.makedirs('documentation', exist_ok=True)

# Save the data dictionary
data_dict_content = """# 🏁 Hack the Track - Data Dictionary

[The entire content above...]
"""

with open('documentation/data_dictionary.md', 'w', encoding='utf-8') as f:
    f.write(data_dict_content)

print("✅ Created documentation/data_dictionary.md")