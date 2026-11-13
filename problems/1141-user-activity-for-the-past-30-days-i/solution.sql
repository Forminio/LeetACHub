select a.activity_date as day, count(a.activity_date) as active_users 
from (
    select distinct aa.user_id, aa.activity_date 
    from Activity aa 
    where aa.activity_date between '2019-06-28' and '2019-07-27'
) a
group by a.activity_date order by a.activity_date
