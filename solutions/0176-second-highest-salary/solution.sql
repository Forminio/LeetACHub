SELECT max(salary ) SecondHighestSalary
FROM Employee
WHERE salary != (SELECT MAX(salary) FROM Employee);
