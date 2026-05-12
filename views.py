import datetime

from django.shortcuts import render
from .models import *
from django.db import connection
from django.db.models import Count

# Create your views here.

def home(request):
    context = {
        'patient_count': Patient.objects.count(),
        'doctor_count': Doctor.objects.count(),
        'appointment_count': Appointment.objects.count(),
        'treatment_count': Treatment.objects.count(),
    }
    return render(request, 'index.html', context)


def patients(request):
    data = Patient.objects.all()
    return render(request, 'patients.html', {'data': data})


def doctors(request):
    data = Doctor.objects.all()
    return render(request, 'doctors.html', {'data': data})


def appointments(request):
    today = datetime.date.today()
    data = Appointment.objects.select_related('patient', 'doctor').all()
    reminders = Appointment.objects.select_related('patient', 'doctor').filter(
        date__gte=today
    ).exclude(status__iexact='completed').order_by('date')[:5]
    return render(request, 'appointments.html', {
        'data': data,
        'reminders': reminders,
    })


def analytics(request):
    disease_counts = Treatment.objects.values('disease').annotate(count=Count('id')).order_by('-count')
    total_treatments = Treatment.objects.count()
    total_diseases = disease_counts.count()
    return render(request, 'analytics.html', {
        'disease_counts': disease_counts,
        'total_treatments': total_treatments,
        'total_diseases': total_diseases,
    })


def billing(request):
    bills = Billing.objects.select_related('patient').all()
    total_amount = sum(b.total_amount for b in bills)
    paid_count = bills.filter(payment_status__iexact='paid').count()
    pending_count = bills.filter(payment_status__iexact='pending').count()
    due_count = bills.exclude(payment_status__iexact='paid').count()

    return render(request, 'billing.html', {
        'bills': bills,
        'total_amount': total_amount,
        'paid_count': paid_count,
        'pending_count': pending_count,
        'due_count': due_count,
    })


def patient_summary_view(request):
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM patient_summary")
    data = cursor.fetchall()
    return render(request, 'summary.html', {'data': data})