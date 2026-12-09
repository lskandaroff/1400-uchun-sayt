from django.shortcuts import render
from django.http import HttpResponse

def home(request):
    return render(request, 'home.html')


def computers(request):
    return render(request, 'computer.html')

def profile(request, username):
    return HttpResponse(f'Bu profil egasi: {username}')

def edit(request, id):
    return HttpResponse(f'{id} id dagi computer edit bolyapti')

def test(request):
    context = {
        'name': 'Ali',
        'age': 22,
        'skills': ['chess', 'football', 'music']
    }
    return render(request, 'test.html', context)