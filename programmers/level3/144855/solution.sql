SELECT b.category, SUM(s.sales) AS total_sales
FROM book AS b
INNER JOIN book_sales AS s
    ON b.book_id = s.book_id
WHERE YEAR(s.sales_date) = 2022 AND MONTH(s.sales_date) = 1
GROUP BY b.category
ORDER BY b.category ASC;
