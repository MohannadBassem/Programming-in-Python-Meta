from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render

from .forms import BookingForm
from .models import Menu


def home(request):
    return render(request, 'index.html')


def about(request):
    return render(request, 'about.html')


def book(request):
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save()
            messages.success(
                request,
                f"Reservation confirmed for {booking.first_name} ({booking.guest_number} guests)!",
            )
            return redirect('book')
    else:
        form = BookingForm()
    return render(request, 'book.html', {'form': form})


def menu(request):
    menu_data = Menu.objects.all().order_by('name')
    return render(request, 'menu.html', {'menu': menu_data})


def display_menu_items(request, pk):
    menu_item = get_object_or_404(Menu, pk=pk)
    return render(request, 'menu_item.html', {'menu_item': menu_item})
