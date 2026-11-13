SELECT Products.product_name, SUM(Orders.unit) AS unit
FROM Products
LEFT JOIN Orders ON Products.product_id = Orders.product_id
WHERE Orders.order_date < '2020-03-01' AND Orders.order_date > '2020-01-31'
GROUP BY Products.product_name 
having unit>99
