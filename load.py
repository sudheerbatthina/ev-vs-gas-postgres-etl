import psycopg2
import pandas as pd
import os

# Database connection
# Database connection (prefer env vars; falls back to defaults)
conn = psycopg2.connect(
    dbname=os.getenv("PGDATABASE", "ev vs gas"),
    user=os.getenv("PGUSER", "postgres"),
    password=os.getenv("PGPASSWORD", "...."),
    host=os.getenv("PGHOST", "127.0.0.1"),
    port=os.getenv("PGPORT", "5432"),
)
cursor = conn.cursor()

# Function to drop existing tables
def drop_tables():
    tables = ['EnvironmentalImpact', 'VehicleOwnership', 'VehicleSafety', 'Performance', 'Cost', 'Station', 'Vehicle', 'Manufacturer', 'VehicleOwner']
    for table in tables:
        cursor.execute(f"DROP TABLE IF EXISTS {table} CASCADE;")
    conn.commit()

# Function to create schema
def create_schema():
    schema_path = os.path.join(os.path.dirname(__file__), 'schema.sql')
    with open(schema_path, 'r') as schema_file:
        cursor.execute(schema_file.read())

# Function to insert data into Manufacturer
def insert_manufacturers(df):
    manufacturer_df = df[['manufacturer_name', 'manufacturer_country']].dropna(how='all')
    for _, row in manufacturer_df.iterrows():
        cursor.execute(
            "INSERT INTO Manufacturer (manufacturer_name, country) VALUES (%s, %s)",
            (row['manufacturer_name'], row['manufacturer_country'])
        )
    conn.commit()

# Function to insert data into Vehicle
def insert_vehicles(df):
    vehicle_df = df[['vehicle_model', 'vehicle_make', 'vehicle_year', 'vehicle_type', 'vehicle_category', 'vehicle_manufacturer_id']].dropna(how='all')
    for _, row in vehicle_df.iterrows():
        cursor.execute(
            "INSERT INTO Vehicle (model, make, vehicle_year, vehicle_type, category, manufacturer_id) VALUES (%s, %s, %s, %s, %s, %s)",
            (row['vehicle_model'], row['vehicle_make'], row['vehicle_year'], row['vehicle_type'], row['vehicle_category'], row['vehicle_manufacturer_id'])
        )
    conn.commit()

# Function to insert data into Station
def insert_stations(df):
    station_df = df[['vehicle_id', 'station_type', 'location', 'fuel_type', 'price', 'availability', 'open_hours']].dropna(how='all')
    for _, row in station_df.iterrows():
        cursor.execute(
            "INSERT INTO Station (vehicle_id, station_type, location, fuel_type, price, availability, open_hours) VALUES (%s, %s, %s, %s, %s, %s, %s)",
            (row['vehicle_id'], row['station_type'], row['location'], row['fuel_type'], row['price'], row['availability'], row['open_hours'])
        )
    conn.commit()

# Function to insert data into Cost
def insert_purchase_costs(df): 
    purchase_cost_df = df[['vehicle_id', 'purchase_price', 'rebate']].dropna(how='all').astype({'vehicle_id': int, 'purchase_price': float, 'rebate': float}) 
    for _, row in purchase_cost_df.iterrows(): 
        cursor.execute("INSERT INTO PurchaseCost (vehicle_id, purchase_price, rebate) VALUES (%s, %s, %s)", 
                       (int(row['vehicle_id']), float(row['purchase_price']), float(row['rebate']))) 
    conn.commit()

def insert_maintenance_costs(df): 
    maintenance_df = df[['vehicle_id', 'fuel_cost', 'maintenance_cost', 'insurance_cost']].dropna(how='all').astype({'vehicle_id': int, 'fuel_cost': float, 'maintenance_cost': float, 'insurance_cost': float})
    for _, row in maintenance_df.iterrows():
        cursor.execute(
            "INSERT INTO MaintenanceCost (vehicle_id, fuel_cost, maintenance_cost, insurance_cost) VALUES (%s, %s, %s, %s)", 
            (int(row['vehicle_id']), float(row['fuel_cost']), float(row['maintenance_cost']), float(row['insurance_cost']))
        )
    conn.commit()


# Function to insert data into Performance
def insert_performances(df):
    performance_df = df[['vehicle_id', 'horsepower', 'torque', 'acceleration', 'top_speed']].dropna(how='all').astype({'vehicle_id': int, 'horsepower': int, 'torque': int, 'acceleration': float, 'top_speed': float})
    for _, row in performance_df.iterrows(): cursor.execute("INSERT INTO Performance (vehicle_id, horsepower, torque, acceleration, top_speed) VALUES (%s, %s, %s, %s, %s)", (int(row['vehicle_id']), int(row['horsepower']), int(row['torque']), float(row['acceleration']), float(row['top_speed'])))
    conn.commit()


# Function to insert data into VehicleSafety
def insert_vehicle_safeties(df):
    safety_df = df[['vehicle_id', 'nhtsa_rating', 'iihs_rating']].dropna(how='all')
    for _, row in safety_df.iterrows():
        cursor.execute("INSERT INTO VehicleSafety (vehicle_id, nhtsa_rating, iihs_rating) VALUES (%s, %s, %s)",
                       (row['vehicle_id'], row['nhtsa_rating'], row['iihs_rating']))
    conn.commit()


# Function to insert data into VehicleOwner
def insert_vehicle_owners(df):
    owner_df = df[['owner_name', 'owner_age', 'owner_location', 'owner_gender']].dropna(how='all')
    for _, row in owner_df.iterrows():
        cursor.execute(
            "INSERT INTO VehicleOwner (owner_name, owner_age, owner_location, gender) VALUES (%s, %s, %s, %s)",
            (row['owner_name'], row['owner_age'], row['owner_location'], row['owner_gender'])
        )
    conn.commit()

# Function to insert data into VehicleOwnership
def insert_vehicle_ownerships(df):
    ownership_df = df[['ownership_owner_id', 'ownership_vehicle_id', 'ownership_purchase_date', 'ownership_usage_type']].dropna(how='all')
    for _, row in ownership_df.iterrows():
        cursor.execute(
            "INSERT INTO VehicleOwnership (owner_id, vehicle_id, purchase_date, usage_type) VALUES (%s, %s, %s, %s)",
            (row['ownership_owner_id'], row['ownership_vehicle_id'], row['ownership_purchase_date'], row['ownership_usage_type'])
        )
    conn.commit()

# Function to insert data into EnvironmentalImpact
def insert_environmental_impacts(df):
    environmental_df = df[['vehicle_id', 'co2_emission', 'energy_consumption', 'environmental_rating']].dropna(how='all')
    for _, row in environmental_df.iterrows():
        cursor.execute(
            "INSERT INTO EnvironmentalImpact (vehicle_id, co2_emission, energy_consumption, environmental_rating) VALUES (%s, %s, %s, %s)",
            (row['vehicle_id'], row['co2_emission'], row['energy_consumption'], row['environmental_rating'])
        )
    conn.commit()

# Main function to execute the flow
def main():
    # Drop and recreate tables
    drop_tables()
    create_schema()

    # Load data from CSV
    csv_path = '/Users/sudheer/Documents/dmql/generated_data.csv'
    if not os.path.exists(csv_path):
        raise FileNotFoundError(f"CSV file not found at {csv_path}")
    df = pd.read_csv(csv_path)
    print("Columns in DataFrame:", df.columns)

    # Insert data into tables
    insert_manufacturers(df)
    insert_vehicles(df)
    insert_stations(df)
    insert_purchase_costs(df)
    insert_maintenance_costs(df)
    insert_performances(df)
    insert_vehicle_safeties(df)
    insert_vehicle_owners(df)
    insert_vehicle_ownerships(df)
    insert_environmental_impacts(df)

    # Close the database connection
    cursor.close()
    conn.close()
if __name__ == "__main__":
    main()
