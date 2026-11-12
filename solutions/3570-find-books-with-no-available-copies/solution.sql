select l.book_id,title,author,genre,publication_year,total_copies current_borrowers
from library_books l
join (select book_id,sum(ifnull(return_date,1)) counts from borrowing_records
where return_date is null group by book_id) t 
on t.book_id=l.book_id and t.counts=l.total_copies
order by total_copies desc ,title asc
