# Write your MySQL query statement below
select 
if(id%2=0,if(id!=count or count%2=0,id-1,id),if(id!=count or count%2=0 ,id+1,id)) as id,student 
from
Seat,(select count(*) as count from Seat ) as t 
order by 
id Asc
