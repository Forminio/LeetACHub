select id,'Root' type
from Tree
where p_id is null
union all
select distinct t2.p_id,'Inner' type 
from Tree t1 join Tree t2 on t1.id=t2.p_id and t1.p_id is not null
union all
select id,'Leaf' type 
from Tree
where id not in (select t2.p_id from Tree t1 join Tree t2 on t1.id=t2.p_id)
and p_id is not null
