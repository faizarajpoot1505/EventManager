from django.shortcuts import render, redirect
from .forms import EventForm, AttendeeForm
from django.http import HttpResponse
from .models import Event, Attendee
from django.contrib import messages
from django.contrib.auth.decorators import login_required

# Create your views here.
def home(request):
    events = Event.objects.all()
    return render(request, 'home.html', {'events': events})


def create_event(request):
    if request.method == 'POST':
        form = EventForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
        
    else:
        form = EventForm() 
    return render(request, 'events/create_event.html', {'form': form})

@login_required
def register_event(request):
    if request.method == 'POST':
        form = AttendeeForm(request.POST)
        if form.is_valid():
            attendee = form.save() 
            messages.success(request, "Registration Successful! Check your email.")
            return redirect('ticket', attendee_id = attendee.id) 
    else:
        form = AttendeeForm()

    return render(request, 'events/register.html', {'form': form})


def success(request):
    return HttpResponse("Registration Successful! Check your email.")


def ticket(request, attendee_id):
    attendee = Attendee.objects.get(id=attendee_id)
    return render(request, 'ticket.html', {'attendee': attendee})

