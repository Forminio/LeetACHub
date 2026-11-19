select 
    id,'Root' type
from Tree
where p_id is null
union all
select 
    t1.id,'Inner' type
from Tree t1 
join Tree t2 
    on t1.id = t2.p_id and t1.p_id is not null
group by t1.id
union all
select 
    id,'Leaf' type
from Tree t1 
where not exists(
    select 1
    from Tree t2
    where t1.id= t2.p_id
)
and p_id is not null
