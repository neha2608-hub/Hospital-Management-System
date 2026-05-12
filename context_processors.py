import datetime

from .models import Appointment


def upcoming_appointments(request):
    today = datetime.date.today()
    appointments = Appointment.objects.select_related('patient', 'doctor').filter(
        date__gte=today
    ).exclude(status__iexact='completed').order_by('date')[:5]
    return {'upcoming_appointments': appointments}
