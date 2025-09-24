
import requests
from django.shortcuts import render

def home(request):
    rate = None
    result = None
    input_amount = request.GET.get("amount")
    input_type = request.GET.get("type")
    
    try:
        response = requests.get("https://api.exchangerate.host/latest?base=USD&symbols=UZS")
        data = response.json()
        rate = data["rates"]["UZS"]
    except:
        rate = None

    
    return render(request, "currency/home.html", {
        "rate": rate,
        "input_amount": input_amount,
        "input_type": input_type,
        "result": result
    })
