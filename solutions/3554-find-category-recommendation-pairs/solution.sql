select 
    category1,
    category2,
    count(*) customer_count
from (
    select 
        t1.category category1,
        t2.category category2
    from (
        select 
            p1.user_id,
            p2.category category
        from ProductPurchases p1 
        left join ProductInfo p2 
            on p1.product_id = p2.product_id
    ) t1
    left join (
        select 
            p1.user_id,
            p2.category category
        from ProductPurchases p1 
        left join ProductInfo p2 
            on p1.product_id = p2.product_id
    ) t2 
    on t1.category != t2.category 
        and t1.category < t2.category 
        and t1.user_id = t2.user_id
    where t2.category is not null
    group by 
        t1.user_id, 
        category1, 
        category2
) t 
group by 
    category1, 
    category2
having customer_count >= 3
order by 
    customer_count desc,
    category1,
    category2
