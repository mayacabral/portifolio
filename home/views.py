from django.shortcuts import render


def home(request):
    return render(
        request,
        'home/home.html'
    )


def home(request):
    return render(
        request,
        'home/quemsou.html'
    )
