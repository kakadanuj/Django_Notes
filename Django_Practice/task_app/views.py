from datetime import datetime

import requests
from django.http import HttpResponse
from django.shortcuts import render

from task_app.models import Products

API_BASE_URL = 'https://fakestoreapi.com'
IMAGE_BASE_URL = 'https://i.pravatar.cc'


# ---------------------------------------------------------------- Day 2: views and URL routing
def display_message(request):
    message = "Hello, welcome at streamline tech"
    return HttpResponse(message)


def about(request):
    return HttpResponse("This is the about page")


# ---------------------------------------------------------------- Day 3 and 4: templates and GET
def home(request):
    data = {
        'Name': 'Anuj Kakad',
        'Role': 'Python Full Stack Intern',
        'City': 'Pune',
        'Country': 'India',
    }
    return render(request, 'home.html', data)


def date(request):
    context = {'current_date': datetime.now()}
    return render(request, 'date.html', context)


def calculator(request):
    # Example URL: /task_app/calculator/?a=10&b=5&message=Add
    message = ''
    if request.method == 'GET':
        operation = request.GET.get('message')
        if operation not in ('Add', 'Sub', 'Mul', 'Div'):
            return HttpResponse("Invalid Operation")

        try:
            a = int(request.GET.get('a'))
            b = int(request.GET.get('b'))
        except (TypeError, ValueError):
            return HttpResponse("Please send valid numbers in a and b")

        if operation == 'Add':
            message = a + b
        elif operation == 'Sub':
            message = a - b
        elif operation == 'Mul':
            message = a * b
        else:
            if b == 0:
                return HttpResponse("Division by zero is not allowed")
            message = a / b

    return HttpResponse(f"The Result is :- {message}")


# ---------------------------------------------------------------- Day 5: template tags
def ifdemo(request):
    Data = {
        'id': 101,
        'name': 'rohan',
        'age': 21,
        'mob_no': '9000000001',
        'is_user': False,
    }
    dict1 = {'data': Data}
    return render(request, 'ifdemo.html', dict1)


def fordemo(request):
    Products_list = [
        {'id': 101, "prod_name": "shirt", "price": 500, "quantity": 5},
        {'id': 102, "prod_name": "shorts", "price": 1000, "quantity": 2},
        {'id': 103, "prod_name": "jeans", "price": 700, "quantity": 1},
        {'id': 104, "prod_name": "hat", "price": 200, "quantity": 4},
        {'id': 105, "prod_name": "formal shirt", "price": 400, "quantity": 10},
    ]
    dict1 = {'products': Products_list}
    return render(request, 'fordemo.html', dict1)


# ---------------------------------------------------------------- Day 6: consuming a REST API
def CallRestAPI(request):
    # Helper function: it is not connected to any URL
    response = requests.get(API_BASE_URL + "/users", timeout=10)
    return response


def user_Data(request):
    try:
        response = CallRestAPI(request)
    except requests.RequestException:
        return HttpResponse("Could not reach the Fake Store API. Check your internet connection.", status=503)
    context = {'users': response.json()}
    return render(request, 'userdata.html', context)


def userData2(request):
    try:
        response = CallRestAPI(request)
    except requests.RequestException:
        return HttpResponse("Could not reach the Fake Store API. Check your internet connection.", status=503)
    context = {"users": response.json(), 'image': IMAGE_BASE_URL}
    return render(request, 'userData2.html', context)


# ---------------------------------------------------------------- Day 7: POST, CSRF and next/previous
def CallRestAPI2(userid):
    response = requests.get(f"{API_BASE_URL}/users/{userid}", timeout=10)
    return response


def Load_users(request):
    if request.method == "POST":
        counter = int(request.POST.get('useridcounter') or 1)
        if request.POST.get("btnNext"):
            counter += 1
            if counter >= 11:
                counter = 1
        elif request.POST.get("btnPrevious"):
            counter -= 1
            if counter <= 0:
                counter = 1
    else:
        counter = 1

    try:
        response = CallRestAPI2(counter)
    except requests.RequestException:
        return HttpResponse("Could not reach the Fake Store API. Check your internet connection.", status=503)
    context = {"user": response.json(), "image": IMAGE_BASE_URL}
    return render(request, 'load_user.html', context)


# ---------------------------------------------------------------- Day 9: static files
def static_function(request):
    return render(request, 'demo.html')


# ---------------------------------------------------------------- Day 13: media files
def display_products(request):
    products = Products.objects.all()
    return render(request, 'products.html', {'products': products})
