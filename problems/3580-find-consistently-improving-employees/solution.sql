SELECT
    e.employee_id,
    e.name,
    t.r3 - t.r1 AS improvement_score
FROM employees e
JOIN (
    SELECT
        employee_id,
        MAX(CASE WHEN rn = 1 THEN rating END) AS r3,  -- 最新
        MAX(CASE WHEN rn = 2 THEN rating END) AS r2,
        MAX(CASE WHEN rn = 3 THEN rating END) AS r1   -- 倒数第三
    FROM (
        SELECT
            employee_id,
            rating,
            ROW_NUMBER() OVER (PARTITION BY employee_id ORDER BY review_date DESC) AS rn
        FROM performance_reviews
    ) ranked
    WHERE rn <= 3
    GROUP BY employee_id
    HAVING COUNT(*) = 3
) t ON e.employee_id = t.employee_id
WHERE t.r1 < t.r2 AND t.r2 < t.r3
ORDER BY improvement_score DESC, e.name ASC;
