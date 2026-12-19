select if(
           id % 2 = 0,id - 1,
           if(
               id = (select max(id) from Seat) and id % 2 = 1,id,id + 1
           )
       ) id,
       student
from Seat
order by id
