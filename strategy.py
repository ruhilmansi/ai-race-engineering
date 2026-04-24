import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression

class StrategyEngine:
    def __init__(self, dataset_path):
        self.df = pd.read_csv(dataset_path)
        self.prepare_data()

    def prepare_data(self):
        self.df = self.df.sort_values(['driver_code', 'lap_number'])
        self.df = self.calculate_stints(self.df)

    def calculate_stints(self, df):
        stint_id = 1
        current_driver = None
        prev_lap = -1
        
        stint_ids = []
        tire_ages = []
        
        for _, row in df.iterrows():
            if (row['driver_code'] != current_driver or 
                row['lap_number'] != prev_lap + 1 or 
                row['lap_time_sec'] > 120): # let > 120s is a pit stop or slow lap
                stint_id += 1
                current_driver = row['driver_code']
                tire_age = 1
            else:
                tire_age += 1
                
            stint_ids.append(stint_id)
            tire_ages.append(tire_age)
            prev_lap = row['lap_number']
            
        df['stint_id'] = stint_ids
        df['tire_age'] = tire_ages
        return df

    def get_driver_stats(self, driver_code):
        return self.df[self.df['driver_code'] == driver_code]

    def predict_degradation(self, driver_code):
        driver_df = self.get_driver_stats(driver_code)
        racing_laps = driver_df[driver_df['lap_time_sec'] < 105] 
        
        if len(racing_laps) < 5:
            return 0.05 
            
        X = racing_laps[['tire_age']]
        y = racing_laps['lap_time_sec']
        
        model = LinearRegression()
        model.fit(X, y)
        return model.coef_[0] 

if __name__ == "__main__":
    engine = StrategyEngine('datasets/F1 2026 Bahrain Testing Day 2.csv')
    print("--- strategy ---")
    print(f"total rows: {len(engine.df)}")
    deg = engine.predict_degradation("GAS")
    print(f"degradation (GAS): {deg:.4f} s/lap")
    print(engine.df[['driver_code', 'lap_number', 'stint_id', 'tire_age']].head())