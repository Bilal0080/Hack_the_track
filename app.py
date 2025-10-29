import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os
import json
from datetime import datetime, timedelta

def create_dataset():
    """Create the complete racing dataset"""
    print("🏁 Creating Hack the Track Dataset...")
    
    # Create directories
    os.makedirs('lap_times', exist_ok=True)
    os.makedirs('telemetry', exist_ok=True)
    os.makedirs('car_setups', exist_ok=True)
    os.makedirs('race_info', exist_ok=True)
    
    # 1. Create lap times data
    print("📊 Creating lap times data...")
    np.random.seed(42)
    
    laps_data = []
    lap_id = 1
    cars = ['TOY_01', 'TOY_02', 'TOY_03']
    drivers = ['DRV_ALO', 'DRV_SAI', 'DRV_HAM']
    driver_names = ['Fernando Alonso', 'Carlos Sainz', 'Lewis Hamilton']
    
    for car, driver, driver_name in zip(cars, drivers, driver_names):
        base_lap_time = 87.0 + np.random.uniform(-0.3, 0.3)
        compound = np.random.choice(['SOFT', 'MEDIUM', 'HARD'])
        fuel = 110.0
        position = np.random.randint(1, 4)
        
        for lap in range(1, 21):
            # Realistic lap time variations
            lap_time_variation = np.random.normal(0, 0.15)
            fuel_effect = (fuel - 100) * 0.025  # Fuel penalty
            tire_degradation = (lap - 1) * 0.012  # Tire wear
            
            lap_time = base_lap_time + lap_time_variation + fuel_effect + tire_degradation
            
            # Sector times
            sector_1 = (lap_time / 3) * (0.98 + np.random.uniform(0, 0.03))
            sector_2 = (lap_time / 3) * (0.99 + np.random.uniform(0, 0.03))
            sector_3 = lap_time - sector_1 - sector_2
            
            laps_data.append({
                'lap_id': f'LAP_{lap_id:03d}',
                'car_id': car,
                'driver_id': driver,
                'driver_name': driver_name,
                'lap_number': lap,
                'lap_time': round(lap_time, 3),
                'sector_1_time': round(sector_1, 3),
                'sector_2_time': round(sector_2, 3),
                'sector_3_time': round(sector_3, 3),
                'compound': compound,
                'tyre_age': lap,
                'fuel_at_start': round(fuel, 1),
                'pit_stop_this_lap': 1 if lap in [8, 16] else 0,
                'position': position,
                'interval_to_leader': 0.0 if position == 1 else round(np.random.uniform(2, 12), 1)
            })
            
            fuel -= 2.3  # Fuel consumption
            lap_id += 1
            
            # Position changes (realistic racing)
            if lap in [5, 12, 18] and position > 1:
                if np.random.random() < 0.6:  # 60% chance of overtake
                    position -= 1
            elif lap in [7, 14] and position < 3:
                if np.random.random() < 0.3:  # 30% chance of being overtaken
                    position += 1
    
    df_laps = pd.DataFrame(laps_data)
    df_laps.to_csv('lap_times/lap_summary.csv', index=False)
    print(f"✅ Created lap_times/lap_summary.csv with {len(df_laps)} records")

    # 2. Create telemetry data
    print("📡 Creating telemetry data...")
    telemetry_data = []
    base_time = datetime(2024, 3, 15, 14, 23, 45)
    
    # Simulate different track sectors
    for i in range(300):  # 15 seconds at 20Hz
        timestamp = base_time + timedelta(milliseconds=i * 50)
        session_time = 1245.67 + (i * 0.05)
        
        # Simulate a lap with different phases
        if i < 60:  # Main straight + DRS
            speed = 290 + np.random.uniform(-3, 3)
            throttle = 1.0
            brake = 0.0
            steering = np.random.uniform(-0.05, 0.05)
            rpm = 12000
        elif i < 120:  # Heavy braking zone
            speed = 290 - (i - 60) * 2.8 + np.random.uniform(-2, 2)
            throttle = 0.0
            brake = min(1.0, (i - 60) / 25)
            steering = np.random.uniform(0.4, 0.7)
            rpm = 9500 + (i - 60) * 10
        elif i < 180:  # Slow corner
            speed = 135 + np.random.uniform(-4, 4)
            throttle = 0.4 + np.random.uniform(0, 0.2)
            brake = 0.0
            steering = np.random.uniform(0.6, 0.9)
            rpm = 8000
        elif i < 240:  # Medium speed corner
            speed = 185 + np.random.uniform(-3, 3)
            throttle = 0.7 + np.random.uniform(0, 0.2)
            brake = 0.0
            steering = np.random.uniform(0.3, 0.6)
            rpm = 9500
        else:  # Acceleration zone
            speed = 185 + (i - 240) * 1.5 + np.random.uniform(-2, 2)
            throttle = min(1.0, 0.8 + (i - 240) / 80)
            brake = 0.0
            steering = np.random.uniform(0.1, 0.3)
            rpm = 10000 + (i - 240) * 15
        
        telemetry_data.append({
            'timestamp': timestamp,
            'car_id': 'TOY_01',
            'driver_id': 'DRV_ALO',
            'session_id': 'RACE_001',
            'lap_number': 12,
            'session_time': round(session_time, 2),
            'position_x': np.sin(i * 0.1) * 100,
            'position_y': np.cos(i * 0.1) * 100,
            'speed_kmh': round(max(80, speed), 1),
            'throttle': round(throttle, 2),
            'brake': round(brake, 2),
            'steering_angle': round(steering, 3),
            'engine_rpm': int(rpm),
            'gear': max(3, min(8, int(4 + speed / 45))),
            'drs_status': 1 if i < 50 and speed > 250 else 0,
            'ers_deploy_mode': np.random.choice([0, 1]),
            'ers_energy_remaining': round(100 - (i * 0.08), 1),
            'brake_temp_front_left': 450 + np.sin(i * 0.1) * 50,
            'brake_temp_front_right': 445 + np.sin(i * 0.1) * 45,
            'tyre_pressure_front_left': 27.3 + np.random.uniform(-0.3, 0.3),
            'tyre_pressure_front_right': 27.4 + np.random.uniform(-0.3, 0.3),
            'tyre_temp_surface_front_left': 90 + np.sin(i * 0.2) * 15,
            'tyre_temp_surface_front_right': 92 + np.sin(i * 0.2) * 13,
            'g_force_lateral': round(np.sin(i * 0.2) * 2.5, 2),
            'g_force_longitudinal': round(np.cos(i * 0.2) * 1.8, 2),
            'fuel_remaining': round(48 - (i * 0.02), 1),
            'track_temperature': 42.0,
            'air_temperature': 26.0,
            'rain_level': 0.0
        })
    
    df_telemetry = pd.DataFrame(telemetry_data)
    df_telemetry.to_csv('telemetry/race_1_telemetry.csv', index=False)
    print(f"✅ Created telemetry/race_1_telemetry.csv with {len(df_telemetry)} records")

    # 3. Create additional data files
    print("⚙️ Creating configuration files...")
    
    # Car setups
    setups = [
        {
            "car_id": "TOY_01",
            "race_id": "RACE_001",
            "driver_id": "DRV_ALO",
            "setup_parameters": {
                "front_wing": 11,
                "rear_wing": 9,
                "diffuser_setting": 5,
                "suspension_front": 6,
                "suspension_rear": 7,
                "brake_balance": 57,
                "ers_deployment": "AGGRESSIVE",
                "fuel_load_start": 110
            },
            "tyre_strategy": {
                "starting_compound": "SOFT",
                "stint_1_laps": 8,
                "stint_2_compound": "MEDIUM",
                "stint_2_laps": 12
            }
        }
    ]
    
    with open('car_setups/car_configurations.json', 'w') as f:
        json.dump(setups, f, indent=2)
    print("✅ Created car_setups/car_configurations.json")
    
    # Circuit info
    circuit = {
        "circuit_id": "CIRC_01",
        "circuit_name": "Suzuka International Racing Course",
        "country": "Japan",
        "track_length_km": 5.807,
        "corners": 18,
        "lap_record": 85.881,
        "drs_zones": 2,
        "elevation_changes": 40.2
    }
    
    with open('race_info/circuit_details.json', 'w') as f:
        json.dump(circuit, f, indent=2)
    print("✅ Created race_info/circuit_details.json")
    
    print("\n🎉 Dataset creation complete!")
    return df_laps, df_telemetry

def analyze_data():
    """Analyze the racing data with comprehensive insights"""
    print("\n" + "="*60)
    print("🏎️  HACK THE TRACK - RACING DATA ANALYSIS")
    print("="*60)
    
    try:
        # Load data
        lap_times = pd.read_csv('lap_times/lap_summary.csv')
        telemetry = pd.read_csv('telemetry/race_1_telemetry.csv')
        
        print("✅ Data loaded successfully!")
        print(f"📊 Lap times records: {len(lap_times)}")
        print(f"📡 Telemetry records: {len(telemetry)}")
        
        # Basic statistics
        print("\n📈 RACE STATISTICS:")
        print("-" * 40)
        
        # Driver performance
        driver_stats = lap_times.groupby(['driver_id', 'driver_name']).agg({
            'lap_time': ['mean', 'std', 'min', 'count'],
            'position': 'min'
        }).round(3)
        
        print("\n🏆 DRIVER PERFORMANCE:")
        for driver in driver_stats.index:
            mean_time = driver_stats.loc[driver, ('lap_time', 'mean')]
            std_dev = driver_stats.loc[driver, ('lap_time', 'std')]
            best_time = driver_stats.loc[driver, ('lap_time', 'min')]
            best_pos = driver_stats.loc[driver, ('position', 'min')]
            print(f"  {driver[1]} ({driver[0]}):")
            print(f"    Average: {mean_time}s | Consistency: ±{std_dev}s")
            print(f"    Best: {best_time}s | Best Position: P{best_pos}")
        
        # Tire analysis
        print("\n🛞 TIRE PERFORMANCE ANALYSIS:")
        tire_stats = lap_times.groupby(['car_id', 'compound']).agg({
            'lap_time': 'mean',
            'tyre_age': 'max'
        }).round(3)
        print(tire_stats)
        
        # Fuel analysis
        print("\n⛽ FUEL CONSUMPTION:")
        fuel_usage = lap_times.groupby('car_id').agg({
            'fuel_at_start': ['first', 'last'],
            'lap_time': 'mean'
        }).round(2)
        print(fuel_usage)
        
        # Create comprehensive visualizations
        print("\n📊 GENERATING ANALYSIS VISUALIZATIONS...")
        
        plt.style.use('seaborn-v0_8')
        fig = plt.figure(figsize=(20, 15))
        
        # 1. Lap time progression
        plt.subplot(3, 3, 1)
        for car in lap_times['car_id'].unique():
            car_data = lap_times[lap_times['car_id'] == car]
            driver_name = car_data['driver_name'].iloc[0]
            plt.plot(car_data['lap_number'], car_data['lap_time'], 
                    label=f"{car} - {driver_name}", marker='o', markersize=3, linewidth=2)
        
        plt.xlabel('Lap Number')
        plt.ylabel('Lap Time (seconds)')
        plt.title('Lap Time Progression by Car', fontsize=14, fontweight='bold')
        plt.legend()
        plt.grid(True, alpha=0.3)
        
        # 2. Position changes
        plt.subplot(3, 3, 2)
        for driver in lap_times['driver_id'].unique():
            driver_data = lap_times[lap_times['driver_id'] == driver]
            driver_name = driver_data['driver_name'].iloc[0]
            plt.plot(driver_data['lap_number'], driver_data['position'], 
                    label=driver_name, marker='s', markersize=4, linewidth=2)
        
        plt.xlabel('Lap Number')
        plt.ylabel('Race Position')
        plt.title('Race Position Evolution', fontsize=14, fontweight='bold')
        plt.legend()
        plt.grid(True, alpha=0.3)
        plt.gca().invert_yaxis()
        
        # 3. Telemetry - Speed and Controls
        plt.subplot(3, 3, 3)
        plt.plot(telemetry['session_time'], telemetry['speed_kmh'], 
                label='Speed (km/h)', color='red', linewidth=2)
        plt.xlabel('Session Time (s)')
        plt.ylabel('Speed (km/h)')
        plt.title('Speed Telemetry', fontsize=14, fontweight='bold')
        plt.grid(True, alpha=0.3)
        
        # 4. Throttle and Brake analysis
        plt.subplot(3, 3, 4)
        plt.plot(telemetry['session_time'], telemetry['throttle'] * 100, 
                label='Throttle %', color='green', linewidth=2)
        plt.plot(telemetry['session_time'], telemetry['brake'] * 100, 
                label='Brake %', color='blue', linewidth=2)
        plt.xlabel('Session Time (s)')
        plt.ylabel('Input Percentage (%)')
        plt.title('Driver Inputs - Throttle & Brake', fontsize=14, fontweight='bold')
        plt.legend()
        plt.grid(True, alpha=0.3)
        
        # 5. Tire temperatures
        plt.subplot(3, 3, 5)
        plt.plot(telemetry['session_time'], telemetry['tyre_temp_surface_front_left'], 
                label='Front Left', linewidth=2)
        plt.plot(telemetry['session_time'], telemetry['tyre_temp_surface_front_right'], 
                label='Front Right', linewidth=2)
        plt.xlabel('Session Time (s)')
        plt.ylabel('Temperature (°C)')
        plt.title('Tire Temperature Evolution', fontsize=14, fontweight='bold')
        plt.legend()
        plt.grid(True, alpha=0.3)
        
        # 6. G-Forces
        plt.subplot(3, 3, 6)
        plt.plot(telemetry['session_time'], telemetry['g_force_lateral'], 
                label='Lateral G', color='orange', linewidth=2)
        plt.plot(telemetry['session_time'], telemetry['g_force_longitudinal'], 
                label='Longitudinal G', color='purple', linewidth=2)
        plt.xlabel('Session Time (s)')
        plt.ylabel('G-Force')
        plt.title('Vehicle G-Forces', fontsize=14, fontweight='bold')
        plt.legend()
        plt.grid(True, alpha=0.3)
        
        # 7. RPM and Gear
        plt.subplot(3, 3, 7)
        ax1 = plt.gca()
        ax2 = ax1.twinx()
        
        ax1.plot(telemetry['session_time'], telemetry['engine_rpm'], 
                color='red', linewidth=2, label='RPM')
        ax2.plot(telemetry['session_time'], telemetry['gear'], 
                color='blue', linewidth=2, label='Gear', linestyle='--')
        
        ax1.set_xlabel('Session Time (s)')
        ax1.set_ylabel('Engine RPM', color='red')
        ax2.set_ylabel('Gear', color='blue')
        plt.title('Engine RPM and Gear Selection', fontsize=14, fontweight='bold')
        
        # 8. Fuel consumption
        plt.subplot(3, 3, 8)
        car_data = lap_times[lap_times['car_id'] == 'TOY_01']
        plt.plot(car_data['lap_number'], car_data['fuel_at_start'], 
                marker='o', color='brown', linewidth=2)
        plt.xlabel('Lap Number')
        plt.ylabel('Fuel (kg)')
        plt.title('Fuel Load Over Race', fontsize=14, fontweight='bold')
        plt.grid(True, alpha=0.3)
        
        # 9. Sector time comparison
        plt.subplot(3, 3, 9)
        sectors = ['sector_1_time', 'sector_2_time', 'sector_3_time']
        sector_means = lap_times[sectors].mean()
        plt.bar(['Sector 1', 'Sector 2', 'Sector 3'], sector_means.values,
               color=['skyblue', 'lightcoral', 'lightgreen'])
        plt.ylabel('Average Time (s)')
        plt.title('Average Sector Times', fontsize=14, fontweight='bold')
        
        plt.tight_layout()
        plt.show()
        
        # Key insights
        print("\n💡 STRATEGIC INSIGHTS:")
        print("-" * 40)
        
        fastest_lap = lap_times.loc[lap_times['lap_time'].idxmin()]
        slowest_lap = lap_times.loc[lap_times['lap_time'].idxmax()]
        
        print(f"🏃 Fastest Lap: {fastest_lap['lap_time']}s by {fastest_lap['driver_name']} (Lap {fastest_lap['lap_number']})")
        print(f"🐌 Slowest Lap: {slowest_lap['lap_time']}s by {slowest_lap['driver_name']} (Lap {slowest_lap['lap_number']})")
        
        # Consistency analysis
        consistency = lap_times.groupby('driver_id')['lap_time'].std().sort_values()
        most_consistent = consistency.index[0]
        most_consistent_name = lap_times[lap_times['driver_id'] == most_consistent]['driver_name'].iloc[0]
        print(f"🎯 Most Consistent: {most_consistent_name} (std: {consistency.iloc[0]:.3f}s)")
        
        # Overtaking analysis
        position_changes = lap_times.groupby('driver_id')['position'].apply(
            lambda x: (x.diff() != 0).sum()
        )
        most_active = position_changes.idxmax()
        most_active_name = lap_times[lap_times['driver_id'] == most_active]['driver_name'].iloc[0]
        print(f"⚡ Most Position Changes: {most_active_name} ({position_changes[most_active]} changes)")
        
        print(f"\n📈 Lap time range: {lap_times['lap_time'].min():.3f}s - {lap_times['lap_time'].max():.3f}s")
        print(f"📊 Average lap time: {lap_times['lap_time'].mean():.3f}s ± {lap_times['lap_time'].std():.3f}s")
        
    except FileNotFoundError as e:
        print(f"❌ Data files not found: {e}")
        print("Please make sure the dataset creation completed successfully.")
    except Exception as e:
        print(f"❌ Error during analysis: {e}")

def main():
    """Main function to run the complete hackathon analysis"""
    print("🚀 Welcome to Hack the Track Racing Analysis!")
    print("This script will:")
    print("1. 🏁 Create a realistic racing dataset")
    print("2. 📊 Analyze performance data")
    print("3. 📈 Generate strategic insights")
    print("4. 🎨 Create comprehensive visualizations")
    
    # Create dataset first
    lap_times, telemetry = create_dataset()
    
    # Then analyze it
    analyze_data()
    
    print("\n🎊 Analysis complete! Ready for hackathon submissions!")
    print("\n💡 Next steps:")
    print("   - Explore the generated CSV files")
    print("   - Modify the analysis for your specific hackathon project")
    print("   - Build predictive models or strategy tools")
    print("   - Create interactive dashboards")

if __name__ == "__main__":
    main()