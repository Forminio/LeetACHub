select Max(num) num from (SELECT num FROM MyNumbers GROUP BY num HAVING COUNT(num) = 1) as c1
