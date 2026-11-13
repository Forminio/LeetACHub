WITH DriverEfficiency AS (
    SELECT 
        t.driver_id,
        d.driver_name,
        -- 计算上半年效率（如果是下半年的数据，返回 NULL）
        AVG(IF(MONTH(t.trip_date) <= 6, t.distance_km / t.fuel_consumed, NULL)) AS first_half_avg,
        -- 计算下半年效率
        AVG(IF(MONTH(t.trip_date) > 6, t.distance_km / t.fuel_consumed, NULL)) AS second_half_avg
    FROM trips t
    JOIN drivers d ON t.driver_id = d.driver_id
    GROUP BY t.driver_id, d.driver_name
)
SELECT 
    driver_id,
    driver_name,
    ROUND(first_half_avg, 2) AS first_half_avg,
    ROUND(second_half_avg, 2) AS second_half_avg,
    ROUND(second_half_avg - first_half_avg, 2) AS efficiency_improvement
FROM DriverEfficiency
WHERE first_half_avg IS NOT NULL 
  AND second_half_avg IS NOT NULL 
  AND second_half_avg > first_half_avg 
ORDER BY efficiency_improvement DESC, driver_name ASC;
