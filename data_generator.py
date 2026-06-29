import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def generate_kolong_data(days=365):
    np.random.seed(42)
    
    start_date = datetime.now() - timedelta(days=days)
    dates = [start_date + timedelta(days=i) for i in range(days)]
    
    # Generate mock data
    # Water Table Depth (meters) - typically fluctuates with seasons (monsoon)
    # Monsoon in Assam is roughly June to September (day 150 to 270)
    base_water_table = 5.0
    seasonal_effect = np.sin(np.linspace(0, 2*np.pi, days)) * 2
    water_table = base_water_table + seasonal_effect + np.random.normal(0, 0.2, days)
    
    # Soil Stability Index (0-100)
    # Decreases when water table is too high (flooding risk)
    soil_stability = 100 - (10 - water_table) * 5 + np.random.normal(0, 2, days)
    soil_stability = np.clip(soil_stability, 0, 100)
    
    # pH Level (6.5 to 8.5 is normal)
    ph_levels = 7.2 + np.random.normal(0, 0.3, days)
    
    # Seismic Activity Score (0-10, mostly low with occasional spikes)
    seismic_score = np.random.exponential(0.5, days)
    seismic_score[seismic_score > 10] = 10
    
    # Flood Risk Probability (0-100%)
    # Higher risk when water table is very high (close to surface)
    flood_risk = np.clip(100 - (water_table * 15), 0, 100) + np.random.normal(0, 5, days)
    flood_risk = np.clip(flood_risk, 0, 100)
    
    df = pd.DataFrame({
        'Date': dates,
        'Water_Table_Depth_m': water_table.round(2),
        'Soil_Stability_Index': soil_stability.round(2),
        'pH_Level': ph_levels.round(2),
        'Seismic_Activity_Score': seismic_score.round(2),
        'Flood_Risk_Percent': flood_risk.round(2)
    })
    
    return df

if __name__ == "__main__":
    df = generate_kolong_data()
    df.to_csv("kolong_river_data.csv", index=False)
    print("Kolong River mock data generated successfully!")
