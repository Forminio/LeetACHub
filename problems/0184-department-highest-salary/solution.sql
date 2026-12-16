select d.name Department,t.name Employee,Salary
from (select *,
dense_rank() over(partition by departmentId order by salary desc) dn
from Employee) t join Department d on t.departmentId=d.id
where dn=1
