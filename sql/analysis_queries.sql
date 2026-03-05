
-- Total revenue
SELECT SUM(revenue) AS total_revenue
FROM saas_growth;

-- Funnel conversion rates
SELECT
SUM(signups)/SUM(visitors) AS visitor_to_signup,
SUM(trials)/SUM(signups) AS signup_to_trial,
SUM(paid_users)/SUM(trials) AS trial_to_paid
FROM saas_growth;

-- Daily revenue trend
SELECT date, revenue
FROM saas_growth
ORDER BY date;
