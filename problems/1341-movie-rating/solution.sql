-- 1. 找出评论最多的用户
(SELECT u.name AS results
 FROM Users u
 JOIN MovieRating r ON u.user_id = r.user_id
 GROUP BY u.user_id, u.name
 ORDER BY COUNT(r.movie_id) DESC, u.name ASC
 LIMIT 1)

UNION ALL

-- 2. 找出2月份平均评分最高的电影
(SELECT m.title AS results
 FROM Movies m
 JOIN MovieRating r ON m.movie_id = r.movie_id
 WHERE r.created_at BETWEEN '2020-02-01' AND '2020-02-29'
 GROUP BY m.movie_id, m.title
 ORDER BY AVG(r.rating) DESC, m.title ASC
 LIMIT 1);
