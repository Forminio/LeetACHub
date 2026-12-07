select MAX(salary) SecondHighestSalary 
from(
select salary,
dense_rank() over(order by salary desc) dn
from Employee ) t
where dn = 2
