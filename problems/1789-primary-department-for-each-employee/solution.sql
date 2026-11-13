# Write your MySQL query statement below
select employee_id,if(count(employee_id)=1, department_id,min(case primary_flag when 'Y' then department_id end)) department_id from Employee group by employee_id
