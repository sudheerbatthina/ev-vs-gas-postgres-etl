-- Active: 1728160052009@@127.0.0.1@5432@ev vs gas
DO $$ DECLARE
    tbl RECORD;
BEGIN
    -- Drop all existing tables in the schema
    FOR tbl IN
        SELECT tablename FROM pg_tables
        WHERE schemaname = 'public'
    LOOP
        EXECUTE format('DROP TABLE IF EXISTS %I CASCADE', tbl.tablename);
    END LOOP;
END $$;

-- Manufacturer Table
CREATE TABLE Manufacturer (
    manufacturer_id SERIAL PRIMARY KEY,
    manufacturer_name VARCHAR(100) NOT NULL,
    country VARCHAR(100) NOT NULL
);

-- Vehicle Table
CREATE TABLE Vehicle (
    vehicle_id SERIAL PRIMARY KEY,
    model VARCHAR(100) NOT NULL,
    make VARCHAR(100) NOT NULL,
    vehicle_year INT NOT NULL,
    vehicle_type VARCHAR(50) NOT NULL, -- EV or Gas
    category VARCHAR(50),
    manufacturer_id INT REFERENCES Manufacturer(manufacturer_id)
);

-- Unified Station Table
CREATE TABLE Station (
    station_id SERIAL PRIMARY KEY,
    vehicle_id INT UNIQUE REFERENCES Vehicle(vehicle_id),
    station_type VARCHAR(50) NOT NULL, -- Charging or Gas
    location VARCHAR(255) NOT NULL,
    fuel_type VARCHAR(50), -- Gasoline, Diesel, Electricity
    price DECIMAL(5,2), -- Price per gallon (Gas) or per 33kWh (EV)
    availability VARCHAR(50), -- Available or Unavailable
    open_hours VARCHAR(50) DEFAULT '24/7'
);


CREATE TABLE Purchasecost (
    cost_id SERIAL PRIMARY KEY,
    vehicle_id INT REFERENCES Vehicle(vehicle_id),
    purchase_price DECIMAL(10,2),
    rebate DECIMAL(10,2),
    UNIQUE (vehicle_id)
);

CREATE TABLE Maintenancecost(
    m_cost_id SERIAL PRIMARY KEY,
    vehicle_id INT REFERENCES Vehicle(vehicle_id),
    fuel_cost DECIMAL(10,2),
    maintenance_cost DECIMAL(10,2),
    insurance_cost DECIMAL(10,2),
    UNIQUE (vehicle_id)
);


-- Performance Table
CREATE TABLE Performance (
    performance_id SERIAL PRIMARY KEY,
    vehicle_id INT REFERENCES Vehicle(vehicle_id),
    horsepower INT,
    torque INT,
    acceleration DECIMAL(5,2), -- in seconds
    top_speed DECIMAL(5,2) -- in mph
);

-- Vehicle Safety Table
CREATE TABLE VehicleSafety (
    safety_id SERIAL PRIMARY KEY,
    vehicle_id INT REFERENCES Vehicle(vehicle_id),
    nhtsa_rating INT, -- 1 to 5 stars
    iihs_rating VARCHAR(50) -- Good, Acceptable, etc.
);

-- Vehicle Owner Table
CREATE TABLE VehicleOwner (
    owner_id SERIAL PRIMARY KEY,
    owner_name VARCHAR(100),
    owner_age INT,
    owner_location VARCHAR(100),
    gender VARCHAR(10)
);

-- Vehicle Ownership Table
CREATE TABLE VehicleOwnership (
    ownership_id SERIAL PRIMARY KEY,
    owner_id INT REFERENCES VehicleOwner(owner_id),
    vehicle_id INT REFERENCES Vehicle(vehicle_id),
    purchase_date DATE,
    usage_type VARCHAR(50) -- Personal or Commercial
);

-- Environmental Impact Table
CREATE TABLE EnvironmentalImpact (
    impact_id SERIAL PRIMARY KEY,
    vehicle_id INT REFERENCES Vehicle(vehicle_id),
    co2_emission DECIMAL(5,2), -- in grams/km for gas vehicles
    energy_consumption DECIMAL(5,2), -- in kWh/100km for EVs
    environmental_rating VARCHAR(50) -- Green, Neutral, Polluter
);
