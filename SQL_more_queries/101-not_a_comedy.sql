-- Lists all shows without the genre Comedy
SELECT s.title
FROM tv_shows AS s
LEFT JOIN tv_show_genres AS sg
       ON sg.show_id = s.id
      AND sg.genre_id = (SELECT id FROM tv_genres WHERE name = 'Comedy')
WHERE sg.show_id IS NULL
ORDER BY s.title;
