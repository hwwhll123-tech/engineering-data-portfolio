-- 电商增长与用户留存分析：核心 SQL

-- 1. 各渠道注册、购买用户与转化率
WITH buyer AS (
    SELECT DISTINCT user_id
    FROM orders
)
SELECT
    u.channel,
    COUNT(DISTINCT u.user_id) AS registered_users,
    COUNT(DISTINCT b.user_id) AS buyers,
    ROUND(1.0 * COUNT(DISTINCT b.user_id) / COUNT(DISTINCT u.user_id), 4) AS user_conversion_rate
FROM users u
LEFT JOIN buyer b ON u.user_id = b.user_id
GROUP BY u.channel
ORDER BY user_conversion_rate DESC;

-- 2. 漏斗
SELECT
    event_name,
    COUNT(DISTINCT user_id) AS users
FROM events
GROUP BY event_name;

-- 3. 月度复购用户
WITH user_month_orders AS (
    SELECT
        user_id,
        strftime('%Y-%m', order_time) AS order_month,
        COUNT(*) AS order_count
    FROM orders
    GROUP BY user_id, strftime('%Y-%m', order_time)
)
SELECT
    order_month,
    COUNT(DISTINCT user_id) AS buyers,
    SUM(CASE WHEN order_count >= 2 THEN 1 ELSE 0 END) AS repeat_buyers,
    ROUND(1.0 * SUM(CASE WHEN order_count >= 2 THEN 1 ELSE 0 END) / COUNT(DISTINCT user_id), 4) AS repeat_rate
FROM user_month_orders
GROUP BY order_month
ORDER BY order_month;
