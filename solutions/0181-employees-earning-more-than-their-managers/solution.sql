SELECT 
  e.name Employee
FROM 
    Employee e
LEFT JOIN 
    Employee m ON e.managerId = m.id
where e.salary > m.salary
