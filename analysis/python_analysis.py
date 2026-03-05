
import pandas as pd

df = pd.read_csv('../data/saas_growth_data.csv')

total_revenue = df['revenue'].sum()
avg_daily_revenue = df['revenue'].mean()

visitor_to_signup = df['signups'].sum() / df['visitors'].sum()
signup_to_trial = df['trials'].sum() / df['signups'].sum()
trial_to_paid = df['paid_users'].sum() / df['trials'].sum()

print("Total Revenue:", total_revenue)
print("Average Daily Revenue:", avg_daily_revenue)

print("Visitor → Signup:", visitor_to_signup)
print("Signup → Trial:", signup_to_trial)
print("Trial → Paid:", trial_to_paid)
