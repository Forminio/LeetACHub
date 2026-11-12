select *
from (
    select 
        'Fall' season,
        category,
        sum(quantity) total_quantity ,
        round(sum(price*quantity),2) total_revenue
    from sales s
    join products p 
        on s.product_id=p.product_id 
        and MONTH(sale_date) IN (9, 10, 11)
    group by category
    order by total_quantity desc,total_revenue desc,category
    limit 1
) t
union all
select *
from (
    select 
        'Spring' season,
        category,
        sum(quantity) total_quantity ,
        round(sum(price*quantity),2) total_revenue
    from sales s
    join products p 
        on s.product_id=p.product_id 
        and MONTH(sale_date) IN (3, 4, 5)
    group by category
    order by total_quantity desc,total_revenue desc,category
    limit 1 
) t
union all
select *
from (
    select 
        'Summer' season,
        category,
        sum(quantity) total_quantity ,
        round(sum(price*quantity),2) total_revenue
    from sales s
    join products p 
        on s.product_id=p.product_id 
        and MONTH(sale_date) IN (6, 7, 8)
    group by category
    order by total_quantity desc,total_revenue desc,category
    limit 1
) t
union all
select *
from (
    select 
        'Winter' season,
        category,
        sum(quantity) total_quantity ,
        round(sum(price*quantity),2) total_revenue
    from sales s
    join products p 
        on s.product_id=p.product_id 
        and MONTH(sale_date) IN (12, 1, 2)
    group by category
    order by total_quantity desc,total_revenue desc,category
    limit 1
) t
