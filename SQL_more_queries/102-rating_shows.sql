-- Lists all shows by their rating sum, highest first
SELECT s.title, COALESCE(SUM(r.rate), 0) AS rating
FROM tv_shows AS s
LEFT JOIN tv_show_ratings AS r ON r.show_id = s.id
GROUP BY s.id, s.title
ORDER BY rating DESC, s.title DESC;
