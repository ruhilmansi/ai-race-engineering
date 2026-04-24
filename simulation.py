from strategy import StrategyEngine
from engineer import RaceEngineerAI
import time

def run_race_simulation(driver_code='NOR'):
    print(f"--- starting ai race simulation for {driver_code} ---")

    engine = StrategyEngine('datasets/F1 2026 Bahrain Testing Day 2.csv')
    ai_engineer = RaceEngineerAI(driver_code)
    driver_laps = engine.get_driver_stats(driver_code)
    deg_rate = engine.predict_degradation(driver_code)
    
    if driver_laps.empty:
        print(f"--- no data found for driver {driver_code} ---")
        return

    for i, (_, lap_data) in enumerate(driver_laps.head(10).iterrows()):
        lap_num = lap_data['lap_number']
        lap_time = lap_data['lap_time']
        tire_age = lap_data['tire_age']
        
        gap_ahead = 2.0 - (i * 0.1)
        gap_behind = 1.5 + (i * 0.05)
        
        print(f"\n[LAP {lap_num}] time: {lap_time} | tire age: {tire_age}")
        
        instruction = ai_engineer.generate_instruction(
            current_lap=lap_num,
            tire_age=tire_age,
            gap_ahead=gap_ahead,
            gap_behind=gap_behind,
            deg_rate=deg_rate
        )
        
        print(f"PIT WALL: {instruction['radio_message']}")
        time.sleep(0.5) 

if __name__ == "__main__":
    run_race_simulation('NOR')