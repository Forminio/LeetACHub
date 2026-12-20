select user_id buyer_id,
join_date,
count(order_date) orders_in_2019
from Users u left join Orders o on user_id=buyer_id 
and order_date between '2019-01-01' and '2019-12-31'
group by user_id
