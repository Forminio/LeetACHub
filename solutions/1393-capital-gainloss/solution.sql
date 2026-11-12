# Write your MySQL query statement below
Select 
    stock_name,
    sum(if(operation='Buy',-price,price)) as capital_gain_loss
from
    Stocks
group by
    Stock_name
