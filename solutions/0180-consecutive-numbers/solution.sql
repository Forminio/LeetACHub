select distinct num ConsecutiveNums
from (
    select 
        num,
        id-row_number() over(partition by num order by id) diff
    from
        Logs
) a
group by num,diff
having count(*) >= 3
