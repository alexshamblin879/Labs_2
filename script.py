
# Create a comprehensive solution for the lab project
# First, let's create sample monster data since the original file doesn't exist

import pandas as pd
import numpy as np

# Generate sample monster data
np.random.seed(42)
n_monsters = 200

monster_types = ['Dragon', 'Goblin', 'Troll', 'Vampire', 'Werewolf', 'Zombie', 'Orc']
habitats = ['Mountain', 'Forest', 'Cave', 'Swamp', 'Castle', 'Desert']
threat_levels = ['Low', 'Medium', 'High', 'Critical']

monster_data = pd.DataFrame({
    'monster_id': range(1, n_monsters + 1),
    'name': [f'Monster_{i}' for i in range(1, n_monsters + 1)],
    'type': np.random.choice(monster_types, n_monsters),
    'habitat': np.random.choice(habitats, n_monsters),
    'health': np.random.randint(50, 500, n_monsters),
    'attack_power': np.random.randint(10, 100, n_monsters),
    'defense': np.random.randint(5, 80, n_monsters),
    'speed': np.random.randint(20, 120, n_monsters),
    'threat_level': np.random.choice(threat_levels, n_monsters),
    'age_years': np.random.randint(1, 1000, n_monsters),
    'gold_dropped': np.random.randint(0, 1000, n_monsters)
})

# Save the data
monster_data.to_csv('monster_data.csv', index=False)
print("Monster data created successfully!")
print("\nFirst 5 rows:")
print(monster_data.head())
print("\nData shape:", monster_data.shape)
print("\nData types:")
print(monster_data.dtypes)
print("\nDescriptive statistics:")
print(monster_data.describe())
