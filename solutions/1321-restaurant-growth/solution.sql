select visited_on,
sum(amount)  over(order by visited_on rows between 6 preceding and current row) amount,
round(avg(amount) over(order by visited_on rows between 6 preceding and current row),2) average_amount
from (
    select visited_on,sum(amount) amount
    from Customer
    group by visited_on
) t
order by visited_on
limit 6,100
