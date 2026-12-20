select product_id,
year first_year,
quantity,
price
from(
select  *,
dense_rank() over(partition by product_id order by year) rn
from Sales s1) t
where rn = 1
