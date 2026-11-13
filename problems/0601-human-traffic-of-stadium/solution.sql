select 
    id,
    visit_date,
    people
from (
    select 
        *,
        id - row_number() over(order by visit_date ) rn 
    from Stadium
    where people >= 100 
) t
where rn in (
    select 
        rn 
    from (
        select 
            id - row_number() over(order by visit_date ) rn 
        from Stadium
        where people >= 100 
    ) t 
    group by rn
    having count(*) >= 3
) 
order by visit_date
