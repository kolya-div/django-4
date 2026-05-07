from django.urls import path 
from .views import ay, ai, ab

urlpatterns = [
    path('ay/',ay),
    path('ai/',ai),
    path('ab/',ab)
]