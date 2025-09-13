from django.urls import path
from .views import me, kvadrat, words, reversed, salomlash, multiple

urlpatterns = [
    path('me/', me),
    path('square/<int:n>/', kvadrat),
    path("len/<str:word>/", words),
    path('reverse/<str:word>/', reversed),
    path('greet/', salomlash),
    path('multiple/', multiple),
]