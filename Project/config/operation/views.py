from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def me(request):
    return HttpResponse("Men django organyapman va bu juda qiziqarli")


def kvadrat(request, n):
    if n != 0:
        return HttpResponse(f"Sonni kvadrati {n ** 2}")

def words(request, word):
    uzunlik=len(word)
    return HttpResponse(f"soz uzunligi {uzunlik}")

def reversed(request, word):
    teskari=word[::-1]
    return HttpResponse(f"Sozni teskarisi {teskari}")

def salomlash(request):
    ism = request.GET.get('ism')
    return HttpResponse(f"Salom {ism}")

def multiple(request):
    a=request.GET.get('a')
    b=request.GET.get('b')
    if a and b:
        a = int(a)
        b= int(b)
        kop= a * b
        return HttpResponse(f'{a} * {b} = {kop}')
    else:
        return HttpResponse('Iltimos ikkita son kiriting')