delete from Person where id in (
    select id from(
    select p1.id
    from Person p1 join Person p2 on p1.email=p2.email and p1.id > p2.id
    ) t
)
