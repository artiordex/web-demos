-- HAVING 조건 예제
SELECT last_name, COUNT(*) AS name_count
FROM actor
GROUP BY last_name
HAVING name_count > 1
ORDER BY name_count DESC;
