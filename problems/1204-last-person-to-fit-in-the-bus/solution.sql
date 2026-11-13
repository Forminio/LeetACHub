select a.person_name from queue ,(
    select person_name ,@pre := @pre +weight as weight from queue,(select @pre := 0) tmp
    order by turn
) a where a.weight < 1001 order by a.weight desc limit 1
