from django.shortcuts import render, redirect

from django.contrib.auth.decorators import login_required
from .forms import AppointmentForm
from .models import Appointment

def book_appointment(request):
    if request.method == 'POST':
        form = AppointmentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('success')
    else:
        form = AppointmentForm()
    return render(request, 'scheduler/book.html', {'form': form})

def success(request):
    return render(request, 'scheduler/success.html')
    @login_required
def appointment_list(request):

def appointment_list(request):
    appointments = Appointment.objects.all().order_by('date', 'time')
    return render(request, 'scheduler/list.html', {'appointments': appointments})
