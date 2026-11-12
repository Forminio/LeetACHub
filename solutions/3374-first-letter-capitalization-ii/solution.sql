WITH RECURSIVE s AS (
  SELECT content_id, content_text, content_text AS rest, 1 AS grp
  FROM user_content

  UNION ALL

  SELECT content_id,
         content_text,
         SUBSTRING(rest, CHAR_LENGTH(REGEXP_SUBSTR(rest, '^ +|^[^ ]+')) + 1),
         grp + 1
  FROM s
  WHERE rest <> ''
),
tokens AS (
  SELECT content_id,
         content_text,
         grp,
         REGEXP_SUBSTR(rest, '^ +|^[^ ]+') AS tok
  FROM s
  WHERE rest <> ''
),
converted AS (
  SELECT content_id,
         content_text,
         grp,
         CASE
           -- 非英文字母开头：整个 token 不变；空格也走这里
           WHEN LEFT(tok, 1) NOT REGEXP '[A-Za-z]' THEN tok

           -- 多个英文字母部分用 - 连接
           WHEN tok REGEXP '^[A-Za-z]+(-[A-Za-z]+)+$' THEN (
             SELECT GROUP_CONCAT(
                      CONCAT(UPPER(LEFT(jt.part, 1)), LOWER(SUBSTRING(jt.part, 2)))
                      ORDER BY jt.idx SEPARATOR '-'
                    )
             FROM JSON_TABLE(
                    CONCAT('["', REPLACE(tok, '-', '","'), '"]'),
                    '$[*]' COLUMNS (
                      idx FOR ORDINALITY,
                      part VARCHAR(255) PATH '$'
                    )
                  ) AS jt
           )

           -- 普通单词
           ELSE CONCAT(UPPER(LEFT(tok, 1)), LOWER(SUBSTRING(tok, 2)))
         END AS new_tok
  FROM tokens
)
SELECT uc.content_id,
       uc.content_text AS original_text,
       COALESCE(
         GROUP_CONCAT(c.new_tok ORDER BY c.grp SEPARATOR ''),
         ''
       ) AS converted_text
FROM user_content uc
LEFT JOIN converted c
  ON c.content_id = uc.content_id
GROUP BY uc.content_id, uc.content_text
ORDER BY uc.content_id;
