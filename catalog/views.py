from django.shortcuts import render, get_object_or_404, redirect
from .models import Restaurant, Subscription
from .forms import BookingForm
from django.contrib import messages

def get_or_create_subscription(request):
    """Get or create subscription for current session"""
    if not request.session.session_key:
        request.session.create()
    
    subscription, created = Subscription.objects.get_or_create(
        session_key=request.session.session_key,
        defaults={'plan': 'free'}
    )
    return subscription

def home_page(request):
    subscription = get_or_create_subscription(request)
    restaurants = Restaurant.objects.all()
    return render(request, 'catalog/index.html', {
        'restaurants': restaurants,
        'subscription': subscription
    })

def restaurant_detail(request, pk):
    subscription = get_or_create_subscription(request)
    restaurant = get_object_or_404(Restaurant, pk=pk)
    
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            first_hall = restaurant.halls.first()
            if first_hall:
                booking.hall = first_hall
                booking.save()
                messages.success(request, 'Заявка отправлена! Мы свяжемся с вами.')
                return redirect('restaurant_detail', pk=pk)
            else:
                messages.error(request, 'Ошибка: у ресторана нет созданных залов!')
    else:
        form = BookingForm()
    
    is_subscribed = subscription.plan in ['pro', 'premium']
    
    return render(request, 'catalog/restaurant_detail.html', {
        'restaurant': restaurant,
        'form': form,
        'subscription': subscription,
        'is_subscribed': is_subscribed
    })


from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user) # Сразу логиним после регистрации
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'registration/register.html', {'form': form})