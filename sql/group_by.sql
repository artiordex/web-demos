-- GROUP BY 그룹화 예제
SELECT last_name, COUNT(*) AS name_count
FROM actor
GROUP BY last_name
ORDER BY name_count DESC
LIMIT 10;
