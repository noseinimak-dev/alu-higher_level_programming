-- Lists all genres by their rating sum, highest first
SELECT g.name, SUM(r.rate) AS rating
FROM tv_genres AS g
JOIN tv_show_genres AS sg ON sg.genre_id = g.id
JOIN tv_show_ratings AS r ON r.show_id = sg.show_id
GROUP BY g.id, g.name
ORDER BY rating DESC, g.name ASC;
