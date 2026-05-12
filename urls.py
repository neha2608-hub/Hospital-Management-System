from django.urls import path
from . import views

urlpatterns = [
    path('', views.home),
    path('patients/', views.patients),
    path('doctors/', views.doctors),
    path('appointments/', views.appointments),
    path('analytics/', views.analytics),
    path('billing/', views.billing),
    path('summary/', views.patient_summary_view),
]
