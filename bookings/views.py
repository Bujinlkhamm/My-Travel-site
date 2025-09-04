from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import BookingForm
from .models import Booking
from django.shortcuts import get_object_or_404
from django.contrib import messages
from django.contrib.admin.views.decorators import staff_member_required
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
import csv
from django.http import HttpResponse

@login_required
def create_booking(request):
    if request.method == "POST":
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.user = request.user  # link booking to logged-in user
            booking.save()
            return redirect("booking_success")  # redirect after booking
    else:
        form = BookingForm()

    return render(request, "bookings/create_booking.html", {"form": form})


@login_required
def booking_success(request):
    return render(request, "bookings/booking_success.html")



@login_required
def my_bookings(request):
    bookings = Booking.objects.filter(user=request.user).order_by("-booking_date")
    return render(request, "bookings/my_bookings.html", {"bookings": bookings})


@login_required
def cancel_booking(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id, user=request.user)
    if booking.status not in ["cancelled", "completed"]:
        booking.status = "cancelled"
        booking.save()
        messages.success(request, "Your booking has been cancelled.")
    else:
        messages.info(request, "This booking cannot be cancelled.")
    return redirect("my_bookings")


@staff_member_required
def update_booking_status(request, booking_id, status):
    """
    Allows admin/staff to update the booking status to 'confirmed' or 'completed'.
    """
    booking = get_object_or_404(Booking, id=booking_id)
    if status in ["confirmed", "completed"]:
        booking.status = status
        booking.save()
        messages.success(request, f"Booking status updated to {status}.")
    else:
        messages.error(request, "Invalid status.")
    return redirect("admin_bookings_list")



@staff_member_required
def admin_bookings_list(request):
    # Get all bookings
    bookings = Booking.objects.all().order_by("-booking_date")

    # --- Search ---
    query = request.GET.get("q")
    if query:
        bookings = bookings.filter(
            destination__icontains=query
        ) | bookings.filter(user__username__icontains=query)

    # --- Filter by status ---
    status_filter = request.GET.get("status")
    if status_filter and status_filter != "all":
        bookings = bookings.filter(status=status_filter)

    # --- Pagination ---
    paginator = Paginator(bookings, 10)  # 10 bookings per page
    page = request.GET.get("page")
    try:
        bookings_page = paginator.page(page)
    except PageNotAnInteger:
        bookings_page = paginator.page(1)
    except EmptyPage:
        bookings_page = paginator.page(paginator.num_pages)

    context = {
        "bookings": bookings_page,
        "query": query or "",
        "status_filter": status_filter or "all",
    }
    return render(request, "bookings/admin_bookings_list.html", context)



@staff_member_required
def export_bookings_csv(request):
    # Get all bookings
    bookings = Booking.objects.all().order_by('-booking_date')

    # --- Search ---
    query = request.GET.get("q")
    if query:
        bookings = bookings.filter(
            destination__icontains=query
        ) | bookings.filter(user__username__icontains=query)

    # --- Filter by status ---
    status_filter = request.GET.get("status")
    if status_filter and status_filter != "all":
        bookings = bookings.filter(status=status_filter)

    # --- Create CSV response ---
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="bookings.csv"'
    writer = csv.writer(response)

    # Write header
    writer.writerow([
        'Booking ID', 'User', 'Destination', 'Travel Date', 'Return Date',
        'People', 'Price', 'Status', 'Booking Date'
    ])

    # Write booking rows
    for b in bookings:
        writer.writerow([
            b.id,
            b.user.username,
            b.destination,
            b.travel_date,
            b.return_date,
            b.num_people,
            b.total_price,
            b.status,
            b.booking_date,
        ])

    return response

@staff_member_required
def bulk_update_bookings(request):
    if request.method == "POST":
        booking_ids = request.POST.getlist("booking_ids")
        new_status = request.POST.get("status")

        if not booking_ids:
            messages.error(request, "No bookings selected.")
        elif new_status not in ["confirmed", "completed", "cancelled"]:
            messages.error(request, "Invalid status selected.")
        else:
            bookings = Booking.objects.filter(id__in=booking_ids)
            bookings.update(status=new_status)
            messages.success(request, f"{bookings.count()} bookings updated to '{new_status}'.")

    return redirect("admin_bookings_list")

def update_booking_status_quick(request, booking_id):
    if request.method == "POST":
        booking = get_object_or_404(Booking, id=booking_id)
        new_status = request.POST.get("status")

        if new_status in dict(Booking.BOOKING_STATUS_CHOICES).keys():
            booking.status = new_status
            booking.save()
            messages.success(request, f"Booking #{booking.id} status updated to {new_status.capitalize()}")
        else:
            messages.error(request, "Invalid status selected.")

    return redirect("admin_bookings_list")