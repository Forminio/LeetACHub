SELECT 
    p1.product_id AS product1_id,
    p2.product_id AS product2_id,
    pi1.category AS product1_category,
    pi2.category AS product2_category,
    COUNT(DISTINCT p1.user_id) AS customer_count -- 推荐用 DISTINCT 兜底
FROM ProductPurchases p1
JOIN ProductPurchases p2 
    ON p1.user_id = p2.user_id 
    AND p1.product_id < p2.product_id -- 强制 A<B 防重复
JOIN ProductInfo pi1 ON p1.product_id = pi1.product_id
JOIN ProductInfo pi2 ON p2.product_id = pi2.product_id
GROUP BY 
    p1.product_id, 
    p2.product_id, 
    pi1.category, 
    pi2.category
HAVING COUNT(DISTINCT p1.user_id) >= 3 -- 同样是至少 3 人
ORDER BY 
    customer_count DESC, 
    product1_id ASC, 
    product2_id ASC;
