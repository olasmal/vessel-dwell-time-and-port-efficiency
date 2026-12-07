import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os

# Configure input directory path containing filtered Aarhus port AIS data
# path = 'data/aarhus_data/2010_Final'
# os.chdir(path)

try:
    # Read AIS port data
    ais_aarhus = pd.read_csv("ais_aarhus_2010.csv")
    
    # Drop Unnamed columns
    ais_aarhus = ais_aarhus.loc[:, ~ais_aarhus.columns.str.contains('^Unnamed')]
    ship_dim = ais_aarhus[["imo", "width", "length"]].drop_duplicates(subset=["imo"])
    
    # Parse timestamp
    ais_aarhus['timestamp'] = pd.to_datetime(ais_aarhus.timestamp)
    ais_aarhus.sort_values(by=['imo', 'timestamp'], inplace=True)
    
    # Calculate time differences and define unique visits
    ais_aarhus['next_timestamp'] = ais_aarhus.groupby(['imo'])['timestamp'].shift(-1)
    ais_aarhus['time_diff'] = ais_aarhus['next_timestamp'] - ais_aarhus['timestamp']
    
    # Enumerate unique port visits (defined by >4 days gap or different ship IMO)
    ais_aarhus.loc[(ais_aarhus['imo'] != ais_aarhus['imo'].shift()) | 
                   (ais_aarhus['time_diff'].shift() > pd.Timedelta(4, 'D')), 'port_visit_id'] = 1
    ais_aarhus['port_visit_id'] = ais_aarhus['port_visit_id'].cumsum().ffill()
    ais_aarhus = ais_aarhus.dropna()
    
    print("Dwell time evaluation loaded and processed successfully!")
except FileNotFoundError:
    print("Skipping live file execution (ais_aarhus_2010.csv not found).")

# Standard clean code for visualization
try:
    # Assuming sp10 and sp18 datasets are pre-loaded arrays/DataFrames from analysis
    # Mock data for demonstration purposes
    sp10_mean = [12.5, 14.2, 11.8, 15.1, 13.9, 16.0]
    sp18_mean = [11.2, 13.5, 12.1, 14.8, 14.2, 15.5]
    
    labels = ['January', 'February', 'March', 'April', 'May', 'June']
    x = np.arange(len(labels))
    width = 0.35
    
    fig, ax = plt.subplots(figsize=(10, 6))
    rects1 = ax.bar(x - width/2, sp10_mean, width, label='2010')
    rects2 = ax.bar(x + width/2, sp18_mean, width, label='2018')
    
    ax.set_ylabel('Dwell hours')
    ax.set_title('Average dwell time by month')
    ax.set_xticks(x)
    ax.set_xticklabels(labels)
    ax.legend()
    fig.tight_layout()
    plt.show()
except Exception as e:
    print(f"Plotting error: {e}")
