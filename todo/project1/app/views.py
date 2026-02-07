from django.shortcuts import render, redirect, get_object_or_404
from .models import CaloriesTracker

def home(request):
    if request.method == "POST":
        food_name = request.POST.get('food_name')
        food_calories = request.POST.get('food_calories')
        image = request.FILES.get('image')

        CaloriesTracker.objects.create(
            food_name=food_name,
            food_calories=food_calories,
            image=image
        )
        return redirect('/')

    data = CaloriesTracker.objects.all()
    return render(request, 'home.html', {'data': data})


def delete(request, id):
    item =CaloriesTracker.objects.get(id=id)
    item.delete()
    return redirect('/')

def update(request, id):
    item =CaloriesTracker.objects.get(id=id)
    if request.method == "POST":
        item.food_name = request.POST.get('food_name')
        item.food_calories = request.POST.get('food_calories')

        if request.FILES.get('image'):
            item.image = request.FILES.get('image')

        item.save()
        return redirect('/')

    return render(request, 'home.html', {
        'update_item': item,
        'data': CaloriesTracker.objects.all()
    })
