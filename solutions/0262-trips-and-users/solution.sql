select 
    request_at Day,
    round(avg(status != 'completed'), 2) `Cancellation Rate`
from Trips t 
where 
    t.client_id not in (
        select users_id 
        from Users 
        where banned = 'Yes' and role = 'client'
    ) 
    and t.driver_id not in (
        select users_id 
        from Users 
        where banned = 'Yes' and role = 'driver'
    ) 
    and request_at between '2013-10-01' and '2013-10-03'
group by request_at
