from django.contrib import admin
from .models import Patient, Doctor, Appointment, Treatment, Billing

# Register your models here.

admin.site.register(Patient)
admin.site.register(Doctor)
admin.site.register(Appointment)
admin.site.register(Treatment)
admin.site.register(Billing)
