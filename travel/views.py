from django.shortcuts import render, redirect
from django.utils.timezone import now
from bookings.models import Booking
from .models import Destination, TravelPackage
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from datetime import datetime
from django.contrib.auth import logout
from .models import Trip

def home(request):
    trips = Trip.objects.all().order_by('season')
    # Group trips by season for easy template looping
    trips_by_season = {}
    for trip in trips:
        if trip.season not in trips_by_season:
            trips_by_season[trip.season] = []
        trips_by_season[trip.season].append(trip)
    
    user_bookings = Booking.objects.filter(user=request.user)[:3] if request.user.is_authenticated else []
    
    return render(request, 'home.html', {
        'trips_by_season': trips_by_season,
        'user_bookings': user_bookings,
    })


def home(request):
    user_bookings = None
    if request.user.is_authenticated:
        user_bookings = Booking.objects.filter(user=request.user).order_by("-travel_date")[:5]

    context = {
        "user_bookings": user_bookings,
    }
    return render(request, "travel/home.html", context)


def my_bookings(request):
    if not request.user.is_authenticated:
        return redirect('login')
    bookings = Booking.objects.filter(user=request.user)
    return render(request, 'travel/my_bookings.html', {'bookings': bookings})


def book_trip(request):
    if request.method == "POST":
        try:
            # Get data from POST request
            destination = request.POST.get("destination")
            travel_date = request.POST.get("travel_date")
            return_date = request.POST.get("return_date")
            num_people = int(request.POST.get("num_people", 1))
            special_requests = request.POST.get("special_requests", "")
            total_price = float(request.POST.get("total_price", 0))
            currency = request.POST.get("currency", "USD")

            # Convert travel_date and return_date to datetime.date
            travel_date = datetime.strptime(travel_date, "%Y-%m-%d").date()
            return_date = datetime.strptime(return_date, "%Y-%m-%d").date() if return_date else None

            # Create booking
            Booking.objects.create(
                user=request.user,
                destination=destination,
                travel_date=travel_date,
                return_date=return_date,
                num_people=num_people,
                special_requests=special_requests,
                total_price=total_price,
                currency=currency,
            )
            messages.success(request, "Your trip has been booked successfully!")
            return redirect("home")
        except Exception as e:
            messages.error(request, f"Error booking trip: {e}")
            return redirect("book_trip")

    return render(request, "travel/book_trip.html")

def logout_view(request):
    logout(request)
    return redirect('home')

# Stub for admin_view if needed
def admin_view(request):
    if not request.user.is_staff:
        return redirect('home')
    # Add admin logic here
    return render(request, 'admin.html')  # Create this template if needed