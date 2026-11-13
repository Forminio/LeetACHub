select t.patient_id,patient_name,age,
datediff(c.test_date,min) recovery_time
from 
( select p.patient_id,patient_name,age,
min(if(result='Positive',test_date,null)) min
from patients p join covid_tests c 
on p.patient_id=c.patient_id
group by patient_id
having  min is not null ) t 
left join covid_tests c 
on c.patient_id = t.patient_id 
and c.test_date > min
where c.result= 'Negative'
group by t.patient_id
order by recovery_time,patient_name
