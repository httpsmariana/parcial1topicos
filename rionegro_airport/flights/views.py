from django.shortcuts import render, redirect
from .models import Flight
from .forms import FlightForm
from django.db.models import Avg

def flight_list(request):
    flights = Flight.objects.all()
    return render(request, 'flights/flight_list.html', {'flights': flights})

def flight_create(request):
    if request.method == 'POST':
        form = FlightForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('flight_list')
    else:
        form = FlightForm()
    return render(request, 'flights/flight_form.html', {'form': form})

def flight_stats(request):
    avg_price = Flight.objects.aggregate(Avg('price'))['price__avg']
    return render(request, 'flights/flight_stats.html', {'avg_price': avg_price})
