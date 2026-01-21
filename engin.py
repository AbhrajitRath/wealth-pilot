import pandas as pd
def calculaate_goal_gap(target_amt_aud, curr_savings_inr, exchange_rate, years):
    target_inr = target_amt_aud * exchange_rate
    gap_inr = target_inr - curr_savings_inr
    months = years*12
    monthly = years/12

    return {
        "Total Target(INR)": round(target_inr, 2), "Gap (INR)": round(gap_inr, 2), "Monthly savings needed(INR)": round(monthly, 2)
    }

result = calculaate_goal_gap(60000, 60000, 65, 1.5)
print("--- YOUR WEALTH PILOT DASHBOARD ---")
for key,value in result.items():
    print(f"{key}: ₹{value}")