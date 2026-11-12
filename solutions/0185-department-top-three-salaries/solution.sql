select 
    d.name Department,
    t.name Employee,
    Salary
from (
    select 
        *,
        dense_rank() over(partition by departmentId order by salary desc) rn
    from Employee
) t 
left join Department d 
    on t.departmentId = d.id 
where rn < 4
