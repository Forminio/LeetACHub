select distinct num ConsecutiveNums 
from
(select num,id-row_number() over (partition by num order by id) diff
from Logs) t
group by diff,num
having count(*)>2
