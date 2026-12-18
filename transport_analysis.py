
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# making a fake dataset of 300 daily travelers
np.random.seed(42)
total_people = 300

transport_modes = ['Bike', 'Car', 'Bus', 'Scooter', 'Rikshaw']
cities = ['Lahore', 'Islamabad', 'Karachi', 'Multan']

data = {
    'person_id': range(1, total_people + 1),
    'city': np.random.choice(cities, total_people),
    'transport': np.random.choice(transport_modes, total_people, p=[0.35, 0.25, 0.20, 0.12, 0.08]),
    'distance_km': np.random.randint(1, 30, total_people),
    'travel_mins': np.random.randint(10, 90, total_people),
    'daily_cost': np.random.randint(0, 800, total_people)
}

df = pd.DataFrame(data)

# 1. checking most used mode of transport
print("--- Most Used Mode of Transport ---")
print(df['transport'].value_counts())

# 2. grouping by transport mode to check average time and cost
print("\n--- Average Time & Cost per Transport ---")
transport_summary = df.groupby('transport')[['distance_km', 'travel_mins', 'daily_cost']].mean().round(1)
print(transport_summary)

# 3. using .apply() with axis=1 to label transport type based on BOTH time and cost
def travel_type(row):
    if row['travel_mins'] <= 25 and row['daily_cost'] <= 200:
        return 'Quick & Cheap'
    elif row['travel_mins'] > 50:
        return 'Long'
    else:
        return 'Regular'

# dont forget axis=1 when checking multiple columns in a row
df['travel_category'] = df.apply(travel_type, axis=1)

print("\n--- Transpost Category Count ---")
print(df['travel_category'].value_counts())


# 4. chaining filter + groupby to check transport used for long travels (> 50 mins)
long_travels = (
    df.query('travel_mins == "Long"')
      .groupby('transport')['person_id']
      .count()
      .sort_values(ascending=False)
)

print("\n--- Transport Used for Long travels ---")
print(long_travels)

# 5. making a simple bar chart
df['transport'].value_counts().plot(kind='bar', color='teal')
plt.title('Most Used Mode of Transport')
plt.xlabel('Transport Mode')
plt.ylabel('Number of People')
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()
