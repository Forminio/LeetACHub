# Write your MySQL query statement below
select * from Users 
where regexp_like(email,'^[a-zA-Z0-9]+@[a-zA-Z]+.com+$')
order by user_id
