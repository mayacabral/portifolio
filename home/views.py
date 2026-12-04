from django.shortcuts import render


def home(request):
    return render(
        request,
        'home/index.html'
    )


def quemsou(request):
    return render(
        request,
        'home/quemsou.html'
    )
