
from rest_framework.decorators import api_view
from rest_framework.response import Response
from datetime import date, timedelta
from .models import Customer, Loan
from .serializers import CustomerSerializer, LoanSerializer
from .services.eligibility import check_eligibility

@api_view(['POST'])
def register(request):
    d = request.data
    approved_limit = round(36*int(d['monthly_income']), -5)
    c = Customer.objects.create(
        first_name=d['first_name'], last_name=d['last_name'],
        phone_number=d['phone_number'], age=d['age'],
        monthly_salary=d['monthly_income'], approved_limit=approved_limit
    )
    return Response(CustomerSerializer(c).data)

@api_view(['POST'])
def check_loan_eligibility(request):
    d = request.data
    c = Customer.objects.get(id=d['customer_id'])
    approved, rate, emi, score = check_eligibility(
        c, float(d['loan_amount']), float(d['interest_rate']), int(d['tenure'])
    )
    return Response({
        "customer_id": c.id,
        "approval": approved,
        "interest_rate": float(d['interest_rate']),
        "corrected_interest_rate": rate,
        "tenure": int(d['tenure']),
        "monthly_installment": emi
    })

@api_view(['POST'])
def create_loan(request):
    d = request.data
    c = Customer.objects.get(id=d['customer_id'])
    approved, rate, emi, _ = check_eligibility(
        c, float(d['loan_amount']), float(d['interest_rate']), int(d['tenure'])
    )
    if not approved:
        return Response({"loan_approved": False, "message": "Loan not eligible"})
    loan = Loan.objects.create(
        customer=c, loan_amount=d['loan_amount'],
        interest_rate=rate, tenure=d['tenure'],
        monthly_installment=emi,
        start_date=date.today(),
        end_date=date.today()+timedelta(days=30*int(d['tenure']))
    )
    c.current_debt += d['loan_amount']
    c.save()
    return Response({"loan_id": loan.id, "loan_approved": True, "monthly_installment": emi})

@api_view(['GET'])
def view_loan(request, loan_id):
    loan = Loan.objects.get(id=loan_id)
    return Response(LoanSerializer(loan).data)

@api_view(['GET'])
def view_loans(request, customer_id):
    loans = Loan.objects.filter(customer_id=customer_id, is_active=True)
    data = []
    for l in loans:
        data.append({
            "loan_id": l.id,
            "loan_amount": l.loan_amount,
            "interest_rate": l.interest_rate,
            "monthly_installment": l.monthly_installment,
            "repayments_left": l.tenure - l.emis_paid_on_time
        })
    return Response(data)
