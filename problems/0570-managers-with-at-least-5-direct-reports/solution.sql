select t.name
from Employee t
join Employee e on e.managerId=t.id
group by t.id
having count(t.id)>4
