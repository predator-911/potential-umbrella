
from datetime import date
from core.models import Loan

def calculate_credit_score(customer):
    loans = Loan.objects.filter(customer=customer)
    if customer.current_debt > customer.approved_limit:
        return 0
    score = 0
    score += min(30, sum(l.emis_paid_on_time for l in loans))
    score += min(20, loans.count()*2)
    score += 20 if loans.filter(start_date__year=date.today().year).exists() else 0
    score += min(30, int(sum(l.loan_amount for l in loans)/100000))
    return min(score, 100)
