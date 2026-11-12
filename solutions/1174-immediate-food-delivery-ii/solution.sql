select   round(count(if(order_date = customer_pref_delivery_date,1,null))/count(*)*100,2) immediate_percentage
from (
    select 
    customer_id,
    order_date,
    customer_pref_delivery_date,
    row_number() over(partition by customer_id order by order_date ) rn
    from Delivery
) t
where rn = 1
