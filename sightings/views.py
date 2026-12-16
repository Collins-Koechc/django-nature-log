from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.core.paginator import Paginator
from .models import Sighting
from .forms import SightingForm


# Create your views here.
@login_required
def sighting_list(request):
    all_sightings = Sighting.objects.filter(user=request.user).order_by('-spotted_at')

    paginator = Paginator(all_sightings, 4)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    if request.method == 'POST':
        form = SightingForm(request.POST, request.FILES)
        if form.is_valid():
         sighting = form.save(commit=False)
         sighting.user = request.user
         sighting.save()
         return redirect('sighting_list')
    else:
        form = SightingForm()
    return render(request, 'sightings/sighting_list.html', {'page_obj': page_obj, 'form': form})


@login_required
def delete_sighting(request, pk):
    sighting = get_object_or_404(Sighting, pk=pk, user=request.user)
    sighting.delete()
    return redirect('sighting_list')

def signup_view(request):
 if request.method == 'POST':
    form = UserCreationForm(request.POST)
    if form.is_valid():
        user = form.save()
        login(request, user)
        return redirect('sighting_list')
 else:
    form = UserCreationForm()
 return render(request, 'sightings/signup.html', {'form': form})            

