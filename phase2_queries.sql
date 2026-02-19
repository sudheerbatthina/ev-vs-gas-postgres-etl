
-- Insert Query:
INSERT INTO Vehicle (model, make, vehicle_year, vehicle_type, category, manufacturer_id)
VALUES ('Model X', 'Tesla', 2024, 'EV', 'SUV', 1);

-- Delete Query:
DELETE FROM vehicle WHERE model = 'Model X'AND make='Tesla' ;

-- Update Query:
UPDATE MaintenanceCost
SET fuel_cost = fuel_cost * 1.1
WHERE vehicle_id = 100 AND maintenance_cost > 2000;

-- Select with Join:
SELECT v.model, v.make, s.station_type, s.price
FROM Vehicle v
JOIN Station s ON v.vehicle_id = s.vehicle_id
WHERE s.availability = 'Available';

-- Select with Group By:
SELECT station_type, COUNT(*) AS total_stations
FROM Station
GROUP BY station_type;

-- SELECT with ORDER BY
-- Get the top 5 most expensive vehicles based on their purchase price.
SELECT v.vehicle_id, v.model, v.make, p.purchase_price
FROM Vehicle v
JOIN PurchaseCost p ON v.vehicle_id = p.vehicle_id
ORDER BY p.purchase_price DESC
LIMIT 5;

-- SELECT with Subquery
-- Retrieve all vehicle details for vehicles that have an above-average maintenance cost.
SELECT v.vehicle_id, v.model, v.make, v.vehicle_year, m.maintenance_cost
FROM Vehicle v
JOIN MaintenanceCost m ON v.vehicle_id = m.vehicle_id
WHERE m.maintenance_cost > (SELECT AVG(maintenance_cost) FROM MaintenanceCost);

--Create procedures/functions for common operations such as inserting,updating, or deleting or selecting records.
-- Stored Procedure Example (Insert Station):
CREATE OR REPLACE FUNCTION add_station(
    v_id INT, s_type VARCHAR, loc VARCHAR, fuel VARCHAR, p DECIMAL, avail VARCHAR, hours VARCHAR)
RETURNS VOID AS $$
BEGIN
    INSERT INTO Station (vehicle_id, station_type, location, fuel_type, price, availability, open_hours)
    VALUES (v_id, s_type, loc, fuel, p, avail, hours);
END;
$$ LANGUAGE plpgsql; 

-- Stored Procedure Example (Insert Maintenance Cost):
CREATE OR REPLACE FUNCTION add_maintenance_cost(
    v_id INT, fuel DECIMAL, maintenance DECIMAL, insurance DECIMAL)
RETURNS VOID AS $$
BEGIN
    INSERT INTO MaintenanceCost (vehicle_id, fuel_cost, maintenance_cost, insurance_cost)
    VALUES (v_id, fuel, maintenance, insurance);
END;
$$ LANGUAGE plpgsql;


-- Stored Procedure Example (Insert Purchase Cost):
CREATE OR REPLACE FUNCTION add_purchase_cost(
    v_id INT, purchase DECIMAL, rebate DECIMAL)
RETURNS VOID AS $$
BEGIN
    INSERT INTO PurchaseCost (vehicle_id, purchase_price, rebate)
    VALUES (v_id, purchase, rebate);
END;
$$ LANGUAGE plpgsql;


--Trigger
CREATE OR REPLACE FUNCTION vehicle_insertion_failure()
RETURNS TRIGGER AS $$
BEGIN
    IF NEW.manufacturer_id IS NULL OR NOT EXISTS (
        SELECT 1 FROM Manufacturer WHERE manufacturer_id = NEW.manufacturer_id
    ) THEN
        RAISE EXCEPTION 'Given Manufacturer ID is inavlid: %', COALESCE(NEW.manufacturer_id::TEXT, 'NULL');
    END IF;
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE OR REPLACE TRIGGER vehicle_insertion
BEFORE INSERT ON Vehicle
FOR EACH ROW
EXECUTE FUNCTION vehicle_insertion_failure();

INSERT INTO Vehicle (model, make, vehicle_year, vehicle_type, category, manufacturer_id)
VALUES ('Model X', 'Tesla', 2025, 'EV', 'Sedan', 9999); -- Assuming 9999 doesn't exist


--indexing
--Query 1: Multi-Table Join
EXPLAIN
SELECT v.model,v.make,m.manufacturer_name,s.location
FROM Vehicle v
JOIN Manufacturer m ON v.manufacturer_id = m.manufacturer_id
JOIN Station s ON v.vehicle_id = s.vehicle_id
WHERE s.availability = 'Available';
-- Index for join between Vehicle and Manufacturer
CREATE INDEX idx_vehicle_manufacturer_id ON Vehicle(manufacturer_id);
-- Index for join between Station and Vehicle
CREATE INDEX idx_station_vehicle_id ON Station(vehicle_id);
-- Index for filtering on availability
CREATE INDEX idx_station_availability ON Station(availability);

--Query 2: Aggregation and Grouping
EXPLAIN
SELECT v.vehicle_type,AVG(mc.maintenance_cost) AS avg_maintenance_cost
FROM Vehicle v
JOIN MaintenanceCost mc ON v.vehicle_id = mc.vehicle_id
GROUP BY v.vehicle_type;

--Optimization:
-- Index for join between Vehicle and MaintenanceCost
CREATE INDEX idx_maintenance_cost_vehicle_id ON MaintenanceCost(vehicle_id);
-- Index for filtering or grouping by vehicle type
CREATE INDEX idx_vehicle_vehicle_type ON Vehicle(vehicle_type);

--Query 3: Filtering and Sorting
EXPLAIN
SELECT v.model,p.horsepower,p.acceleration
FROM Vehicle v
JOIN Performance p ON v.vehicle_id = p.vehicle_id
WHERE v.vehicle_type = 'EV'
ORDER BY p.horsepower DESC, p.acceleration ASC

--Optimization:
-- Index for join between Vehicle and Performance
CREATE INDEX idx_performance_vehicle_id ON Performance(vehicle_id);
-- Index for filtering by vehicle type
CREATE INDEX idx_vehicle_vehicle_type ON Vehicle(vehicle_type);
-- Index for sorting by horsepower and acceleration
CREATE INDEX idx_performance_horsepower_acceleration ON Performance(horsepower DESC, acceleration ASC);