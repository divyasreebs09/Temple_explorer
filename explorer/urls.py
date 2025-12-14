from django.urls import path
from . import views

urlpatterns = [
    path('', views.country, name='country'),             # Home page: select country
    path('states/', views.states, name='states'),        # List of states
    path('temples/', views.temples, name='temples'),     # List of temples in selected state
    path('temple_detail/', views.temple_detail, name='temple_detail'),  # Temple details page
]
