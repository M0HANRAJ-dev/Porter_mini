from django import forms
from .models import Booking

class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ['pickup', 'drop', 'vehicle_type']
        widgets = {
            'vehicle_type': forms.Select(choices=[
                ('Bike', 'Bike'),
                ('Auto', 'Auto'),
                ('Mini Truck', 'Mini Truck'),
            ], attrs={'class': 'form-control'})
        }
