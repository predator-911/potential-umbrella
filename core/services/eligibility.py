
from .credit_score import calculate_credit_score
from .emi import calculate_emi

def check_eligibility(customer, loan_amount, interest_rate, tenure):
    score = calculate_credit_score(customer)
    min_rate = interest_rate
    approved = True

    if score > 50:
        min_rate = interest_rate
    elif 30 < score <= 50:
        min_rate = max(12, interest_rate)
    elif 10 < score <= 30:
        min_rate = max(16, interest_rate)
    else:
        approved = False

    emi = calculate_emi(loan_amount, min_rate, tenure)
    if emi > 0.5 * customer.monthly_salary:
        approved = False

    return approved, min_rate, emi, score
