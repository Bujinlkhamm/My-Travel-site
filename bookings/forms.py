from django import forms
from .models import Booking

class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = [
            "destination",
            "travel_date",
            "return_date",
            "num_people",
            "special_requests",
            "total_price",
        ]
        widgets = {
            "travel_date": forms.DateInput(attrs={"type": "date"}),
            "return_date": forms.DateInput(attrs={"type": "date"}),
        }
