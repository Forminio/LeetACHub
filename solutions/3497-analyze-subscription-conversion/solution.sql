select t1.user_id,
trial_avg trial_avg_duration,
paid_avg  paid_avg_duration
from (
    select user_id,
    round(avg(activity_duration),2) paid_avg
    from UserActivity
    where activity_type = 'paid'
    group by user_id
) t1
left join (
    select user_id,
    round(avg(activity_duration),2) trial_avg
    from UserActivity
    where activity_type = 'free_trial'
    group by user_id
) t2 on t1.user_id=t2.user_id
where trial_avg is not null
order by user_id
