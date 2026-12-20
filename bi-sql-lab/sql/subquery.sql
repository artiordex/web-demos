-- 서브쿼리 예제
-- 출연 영화 수가 평균 이상인 배우 조회
SELECT first_name, last_name
FROM actor
WHERE actor_id IN (
    SELECT actor_id
    FROM film_actor
    GROUP BY actor_id
    HAVING COUNT(*) >= (
        SELECT AVG(film_count)
        FROM (
            SELECT actor_id, COUNT(*) AS film_count
            FROM film_actor
            GROUP BY actor_id
        ) AS counts
    )
)
ORDER BY last_name
LIMIT 10;
