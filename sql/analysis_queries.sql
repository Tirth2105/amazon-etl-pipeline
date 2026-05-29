-- Total Products
SELECT COUNT(*) FROM amazon_products;

-- Average Rating
SELECT AVG(rating) FROM amazon_products;

-- Top Rated Products
SELECT product_name, rating
FROM amazon_products
ORDER BY rating DESC
LIMIT 10;

-- Most Discounted Products
SELECT product_name, discount_percentage
FROM amazon_products
ORDER BY discount_percentage DESC
LIMIT 10;

-- Products Per Category
SELECT category, COUNT(*)
FROM amazon_products
GROUP BY category
ORDER BY COUNT(*) DESC;