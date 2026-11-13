# Write your MySQL query statement below
select 
    Users.name,
    sum(Transactions.amount) as balance 
from
    Users
INNER join 
    Transactions
on
    Users.account=Transactions.account
group by
    Users.name
Having
    sum(Transactions.amount)>10000
