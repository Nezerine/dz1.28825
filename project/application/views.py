from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.


def main(req):
    return HttpResponse("<h1> Добро пожаловать на мой сайт! </h1>")

def about(req):
    return HttpResponse("О нас:\nLorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua.\nUt enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. \nDuis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur. \nExcepteur sint occaecat cupidatat non proident, sunt in culpa qui officia deserunt mollit anim id est laborum.")

def contacts(req):
    return HttpResponse("Email: example@mail.com" + "\n" + "Телефон: +79123456789" + "\n" + "Индекс почты: 354000")

def users(req, name):
    return HttpResponse(f"Привет, {name}!")

def articles(req, id):
    return HttpResponse(f"Статья №{id}")