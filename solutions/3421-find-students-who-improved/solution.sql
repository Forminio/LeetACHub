SELECT 
    student_id,
    subject,
    min(IF(rn1 = 1, score, NULL)) AS first_score,
    min(IF(rn2 = 1, score, NULL)) AS latest_score
FROM (
    SELECT 
        *,
        ROW_NUMBER() OVER(PARTITION BY student_id, subject ORDER BY exam_date) AS rn1,
        ROW_NUMBER() OVER(PARTITION BY student_id, subject ORDER BY exam_date DESC) AS rn2
    FROM Scores
) t
GROUP BY student_id, subject
having latest_score > first_score
