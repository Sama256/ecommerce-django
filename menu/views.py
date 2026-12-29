from django.shortcuts import render
from django.http import HttpResponse

def home(request):
    return HttpResponse("Welcome to Mini Cafe!")


def category_detail(request, category_id):
    return HttpResponse(f"Category ID: {category_id}")


def dish_detail(request, dish_id):
    return HttpResponse(f"Dish ID: {dish_id}")
