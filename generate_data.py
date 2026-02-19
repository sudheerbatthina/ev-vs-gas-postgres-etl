import psycopg2
from faker import Faker
import random
import pandas as pd
from faker_vehicle import VehicleProvider

# Initialize Faker for generating fake data
fake = Faker()
fake.add_provider(VehicleProvider)

# Function to generate vehicle data and return as DataFrame
def generate_vehicles(n, manufacturer_ids):
    vehicle_data = []
    for _ in range(n):
        vehicle_data.append({
            "vehicle_model": fake.vehicle_model(),
            "vehicle_make": fake.vehicle_make(),
            "vehicle_year": random.randint(2000, 2023),  # Random year as integer
            "vehicle_type": random.choice(['EV', 'Gas']),
            "vehicle_category": fake.vehicle_category(),
            "vehicle_manufacturer_id": random.choice(manufacturer_ids)
        })
    vehicle_df = pd.DataFrame(vehicle_data)
    return vehicle_df

# Function to generate manufacturer data and return as DataFrame
def generate_manufacturers(n):
    manufacturer_data = []
    for _ in range(n):
        manufacturer_data.append({
            "name": fake.company(),
            "country": fake.country()
        })
    manufacturer_df = pd.DataFrame(manufacturer_data)
    return manufacturer_df.add_prefix('manufacturer_')

def generate_stations(vehicle_ids, vehicle_types):
    station_data = []
    for vehicle_id, vehicle_type in zip(vehicle_ids, vehicle_types):
        if vehicle_type == 'EV':
            station_type = 'charging'
            fuel_type = 'Electricity'
            price = round(random.uniform(1.0, 2.0), 2)  # Price per 33kWh
        else:
            station_type = 'gas'
            fuel_type = random.choice(['Gasoline', 'Diesel'])
            price = round(random.uniform(2.0, 4.0), 2)  # Price per gallon
        
        station_data.append({
            "vehicle_id": vehicle_id,
            "station_type": station_type,
            "location": fake.address(),
            "fuel_type": fuel_type,
            "price": price,
            "availability": random.choice(['Available', 'Unavailable']),
            "open_hours": '24/7'
        })
    station_df= pd.DataFrame(station_data)
    return station_df


def generate_purchase_cost(vehicle_ids):
    purchase_data = []
    for vehicle_id in vehicle_ids:
        purchase_data.append({
            "vehicle_id": vehicle_id,
            "purchase_price": round(random.uniform(20000, 80000), 2),
            "rebate": round(random.uniform(500, 3000), 2)
        })
    purchase_df = pd.DataFrame(purchase_data)
    return purchase_df

# Function to generate maintenance information
def generate_maintenance_cost(vehicle_ids):
    maintenance_data = []
    for vehicle_id in vehicle_ids:
        maintenance_data.append({
            "vehicle_id": vehicle_id,
            "fuel_cost": round(random.uniform(1000, 4000), 2),
            "maintenance_cost": round(random.uniform(500, 3000), 2),
            "insurance_cost": round(random.uniform(800, 2500), 2) 
        })
    maintenance_df = pd.DataFrame(maintenance_data)
    return maintenance_df

# Function to generate performance data and return as DataFrame
def generate_performances(vehicle_ids):
    performance_data = []
    for vehicle_id in vehicle_ids:
        performance_data.append({
            "vehicle_id": vehicle_id,
            "horsepower": random.randint(100, 400),
            "torque": random.randint(200, 500),
            "acceleration": round(random.uniform(3.0, 10.0), 2),
            "top_speed": round(random.uniform(120.0, 180.0), 2)
        })
    performance_df = pd.DataFrame(performance_data)
    return performance_df

# Function to generate vehicle safety data and return as DataFrame
def generate_vehicle_safeties(vehicle_ids):
    safety_data = []
    for vehicle_id in vehicle_ids:
        safety_data.append({
            "vehicle_id": vehicle_id,
            "nhtsa_rating": random.randint(1, 5),
            "iihs_rating": random.choice(['Good', 'Acceptable', 'Marginal', 'Poor']),        })
    safety_df = pd.DataFrame(safety_data)
    return safety_df

# Function to generate owner data and return as DataFrame
def generate_vehicle_owners(n):
    owner_data = []
    for _ in range(n):
        owner_data.append({
            "name": fake.name(),
            "age": random.randint(18, 70),
            "location": fake.city(),
            "gender": random.choice(['Male', 'Female', 'Other'])
        })
    owner_df = pd.DataFrame(owner_data)
    return owner_df.add_prefix('owner_')

# Function to generate vehicle ownership data and return as DataFrame
def generate_vehicle_ownerships(owner_ids, vehicle_ids):
    ownership_data = []
    for vehicle_id in vehicle_ids:
        ownership_data.append({
            "owner_id": random.choice(owner_ids),
            "vehicle_id": vehicle_id,
            "purchase_date": fake.date_between(start_date='-10y', end_date='today'),
            "usage_type": random.choice(['Personal', 'Commercial'])
        })
    ownership_df = pd.DataFrame(ownership_data)
    return ownership_df.add_prefix('ownership_')

# Function to generate environmental impact data and return as DataFrame
def generate_environmental_impacts(vehicle_ids):
    environmental_data = []
    for vehicle_id in vehicle_ids:
        environmental_data.append({
            "vehicle_id": vehicle_id,
            "co2_emission": round(random.uniform(100.0, 300.0), 2),
            "energy_consumption": round(random.uniform(15.0, 30.0), 2),
            "environmental_rating": random.choice(['Green', 'Neutral', 'Polluter'])
        })
    environmental_df = pd.DataFrame(environmental_data)
    return environmental_df

def main():
    n = 7000
    # Generate the data
    manufacturer_df = generate_manufacturers(n // 2)
    manufacturer_ids = range(1, len(manufacturer_df) + 1)
    vehicle_df = generate_vehicles(n, manufacturer_ids)
    vehicle_ids = range(1, len(vehicle_df) + 1)
    vehicle_types = vehicle_df['vehicle_type'].tolist()
    station_df = generate_stations(vehicle_ids, vehicle_types)
    purchase_cost_df = generate_purchase_cost(vehicle_ids)
    maintenance_cost_df = generate_maintenance_cost(vehicle_ids)
    performance_df = generate_performances(vehicle_ids)
    safety_df = generate_vehicle_safeties(vehicle_ids)
    owner_df = generate_vehicle_owners(n // 2)
    owner_ids = range(1, len(owner_df) + 1) 
    ownership_df = generate_vehicle_ownerships(owner_ids, vehicle_ids)
    environmental_df = generate_environmental_impacts(vehicle_ids)

    # Concatenate all the DataFrames along columns
    concatenated_df = pd.concat([vehicle_df, manufacturer_df, station_df, purchase_cost_df,maintenance_cost_df, performance_df, safety_df, owner_df, ownership_df, environmental_df], axis=1)
    
    # Save as CSV
    concatenated_df.to_csv('/Users/sudheer/Documents/dmql/generated_data.csv', index=False)
    print('Data saved to generated_data.csv')

if __name__ == "__main__":
    main()
