select Department ,Employee, Salary
from (
    select 
         d.name Department ,e.name Employee, Salary,
         dense_rank() over(partition by  e.departmentId ORDER BY e.salary DESC) rn
    from Employee e left join Department d on e.departmentId=d.id
) t where rn = 1
