
-- 1. Display all sensor readings
SELECT *
FROM sensor_readings;

-- 2. Total number of readings
SELECT COUNT(*) AS total_readings
FROM sensor_readings;

-- 3. Average temperature by container
SELECT
    container_id,
    ROUND(AVG(temperature_c), 2) AS avg_temperature
FROM sensor_readings
GROUP BY container_id;

-- 4. Count each risk category
SELECT
    spoilage_risk,
    COUNT(*) AS total
FROM sensor_readings
GROUP BY spoilage_risk;

-- 5. Find high-risk readings
SELECT *
FROM sensor_readings
WHERE spoilage_risk = 'High Risk';

-- 6. Container with highest average temperature
SELECT
    container_id,
    ROUND(AVG(temperature_c), 2) AS avg_temperature
FROM sensor_readings
GROUP BY container_id
ORDER BY avg_temperature DESC
LIMIT 1;
