from django.shortcuts import render, redirect, get_object_or_404
from .forms import BookingForm
from .models import Booking
import random

def home(request):
    return render(request, "home.html")

def profile(request):
    return render(request, "profile.html")

def inbox(request):
    return render(request, "inbox.html")

def support(request):
    return render(request, "support.html")

def settings(request):
    return render(request, "settings.html")

def porter_details(request):
    return render(request, "porter_details.html")

def booking(request):
    if request.method == "POST":
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            # Dummy fare calculation
            fare_map = {"Bike": 100, "Auto": 200, "Mini Truck": 500}
            booking.fare = fare_map.get(booking.vehicle_type, 100) + random.randint(10, 50)
            booking.save()
            return redirect("confirm", booking_id=booking.id)
    else:
        form = BookingForm()
    return render(request, "booking.html", {"form": form})

def confirm(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id)
    return render(request, "confirm.html", {"booking": booking})

def history(request):
    bookings = Booking.objects.all().order_by("-created_at")
    return render(request, "history.html", {"bookings": bookings})

def luggage(request):
    return render(request, "features/luggage.html")

def deliveries(request):
    return render(request, "features/deliveries.html")

def moving_help(request):
    return render(request, "features/moving_help.html")

def groceries(request):
    return render(request, "features/groceries.html")

def furniture(request):
    return render(request, "features/furniture.html")

def event_setup(request):
    return render(request, "features/event_setup.html")

def yard_work(request):
    return render(request, "features/yard_work.html")

def junk_removal(request):
    return render(request, "features/junk_removal.html")
