from django import forms

from .models import Booking


class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ['first_name', 'last_name', 'guest_number', 'comment']
        widgets = {
            'first_name': forms.TextInput(attrs={'placeholder': 'First name'}),
            'last_name': forms.TextInput(attrs={'placeholder': 'Last name'}),
            'guest_number': forms.NumberInput(attrs={'min': 1, 'max': 20, 'placeholder': 'Number of guests'}),
            'comment': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Special requests (optional)'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['comment'].required = False

    def clean_guest_number(self):
        guests = self.cleaned_data['guest_number']
        if guests < 1 or guests > 20:
            raise forms.ValidationError("Please enter between 1 and 20 guests.")
        return guests
