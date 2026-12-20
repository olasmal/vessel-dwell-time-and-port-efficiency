# Vessel Dwell Time and Port Efficiency
### AIS-Based Maritime Analytics and Machine Learning

A data science project that uses Automatic Identification System (AIS) data to estimate vessel dwell time, analyze port efficiency, and predict dwell-time categories using machine learning.

The project focuses on cargo vessel operations at the Port of Aarhus, Denmark, and investigates how vessel dwell times changed between 2010 and 2018. Using geospatial filtering, AIS trajectory processing, weather integration, and predictive modeling, the study demonstrates how AIS data can be transformed into operational insights for maritime logistics and port management.

---

## Project Overview

Port efficiency is strongly influenced by vessel dwell time, the period between a vessel's arrival and departure from a port. Long dwell times contribute to:

- Higher operational costs
- Increased port congestion
- Reduced asset utilization
- Greater environmental impact

This project develops a methodology to calculate vessel dwell time directly from AIS data and evaluates whether improvements in port efficiency occurred over time. It also applies machine learning techniques to predict dwell-time categories based on vessel characteristics and environmental conditions.

---

## Research Questions

1. Can vessel dwell time be accurately derived from AIS data?
2. What changes occurred in vessel dwell time between 2010 and 2018?
3. Can machine learning models predict vessel dwell-time categories?
4. Which predictive model performs best for this task? 

---

## Data Sources

### AIS Data
- Cargo vessel AIS records
- Port of Aarhus
- January–June 2010
- January–June 2018

### Environmental Data
- Wind speed
- Water level

Environmental observations were integrated with vessel visits to evaluate their influence on dwell time predictions. 

---

## Methodology

### 1. AIS Data Preprocessing

AIS datasets contain millions of records and required extensive preprocessing.

Selected attributes:

- IMO number
- Ship type
- Latitude
- Longitude
- Timestamp
- Speed Over Ground (SOG)
- Width
- Length

Data was filtered to include cargo vessels only. Geospatial processing was performed using Python, GeoPandas, and Shapely. 

---

### 2. Geospatial Port Boundary

A custom polygon was created around the Port of Aarhus to identify vessel activity within the port area.

![Alt text](images/polygon_boundary.png)

The polygon extends approximately 3 km offshore and serves as the spatial boundary for detecting arrivals and departures. 

---

### 3. Dwell Time Calculation

A vessel visit is identified when:

- A vessel enters the port area
- Speed drops below 2 knots

Departure is identified when:

- Speed increases above 2 knots within the defined port boundary

Dwell time is calculated as:

```text
Dwell Time = Departure Time − Arrival Time
```

To separate repeated visits by the same vessel, a minimum gap of four days was used between consecutive visits. 

---

### 4. Feature Engineering

Additional features were generated including:

- Vessel width
- Vessel length
- Average wind speed
- Average water level

Example vessel visit dataset:

![EMBEDDEDIMAGE](placeholder-13)

【1-7ab08c】

---

### 5. Dwell-Time Classification

Visits were grouped into three operational categories:

| Category | Duration |
|-----------|-----------|
| Short | 5–24 hours |
| Medium | 25–48 hours |
| Long | 49–72 hours |

This categorization reduces variance and enables classification modeling. 

---

## Machine Learning Models

The following models were evaluated:

- Decision Tree
- Random Forest Classifier (RFC)
- Gradient Boosting (GTB)
- K-Nearest Neighbors (KNN)

Training features:

```python
[
    "width",
    "length",
    "average_wind",
    "ave_water_level"
]
```

5-fold cross-validation was used to reduce overfitting and improve model reliability. 

---

## Decision Tree Example

![Alt text](images/decision_tree_model.png)

The decision tree illustrates how vessel dimensions and environmental conditions contribute to dwell-time classification.
---

## Results

### Port Visits

After filtering operational visits:

| Year | Cargo Vessel Visits |
|--------|-------------------|
| 2010 | 590 |
| 2018 | 599 |

Only a minor increase in vessel visits was observed. 

---

### Dwell-Time Distribution

![Alt text](images/dwell_time_histogram.png)

Most vessel visits fall into the short-duration category, while medium and long visits occur less frequently.

---

### Dwell-Time Comparison

![Alt text](images/dwell_time_distribution.png)

Key findings:

- Average dwell time in 2010: ~21 hours
- Average dwell time in 2018: ~25 hours
- Dwell time increased by approximately 4 hours between the two periods

Contrary to expectations, no decrease in dwell time was observed despite technological and operational advances. 

---

### Monthly Dwell-Time Trends

![Alt text](images/average_dwell_time_by_month.png)

Monthly analysis showed consistently higher dwell times in 2018 compared with 2010. 

---

## Model Performance

| Model | Accuracy | Standard Deviation |
|---------|----------|-------------------|
| K-Nearest Neighbors | 76% | 0.04 |
| Random Forest | 75% | 0.02 |
| Gradient Boosting | 75% | 0.03 |

KNN achieved the highest classification accuracy among the evaluated models. 

---

### Classification Results

![Alt text](images/class_prediction_error.png)

The models performed well for short-duration visits but struggled with long-duration visits because of class imbalance within the dataset. 

---

## Technology Stack

### Programming
- Python

### Data Analysis
- Pandas
- NumPy

### Visualization
- Matplotlib
- Seaborn

### Geospatial Processing
- GeoPandas
- Shapely
- Folium

### Machine Learning
- Scikit-learn
- Yellowbrick

### Supporting Tools
- Microsoft Excel

---

## Repository Structure

```text
├── data/
│   ├── ais_2010/
│   ├── ais_2018/
│   └── weather/
│
├── notebooks/
│   ├── AIS_data_analysis.ipynb
│   └── AIS_data_analysis_1.ipynb
│
├── src/
│   ├── preprocessing.py
│   ├── dwell_time.py
│   └── modeling.py
│
├── figures/
│
├── thesis/
│   └── Master_Report.pdf
│
└── README.md
```

---

## Key Contributions

- Developed a repeatable AIS-based dwell-time estimation framework
- Applied geospatial filtering techniques to port operations analysis
- Compared port efficiency across multiple years
- Integrated environmental data with vessel operations
- Built machine learning models for dwell-time classification
- Demonstrated how AIS data can support maritime logistics analytics and port performance evaluation


---

## Future Improvements

- Include additional years of AIS observations
- Expand analysis to multiple ports
- Incorporate berth availability and cargo volume features
- Address class imbalance through resampling methods
- Explore deep learning and ensemble approaches
- Develop real-time dwell-time prediction systems


---

## Author

**Adnan Khan**

Master's Research Project

**Topic:** Vessel Dwell Time Modeling and Port Efficiency Analysis using AIS Data

---
