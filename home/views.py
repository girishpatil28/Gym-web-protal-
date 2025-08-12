from django.shortcuts import render

def home(request):
    context = {
        'gym_name': 'PowerFit Gym',
        'welcome_message': 'Transform Your Body, Transform Your Life',
    }
    return render(request, 'home/index.html', context)

def about(request):
    return render(request, 'home/about.html')

def contact(request):
    return render(request, 'home/contact.html')

def gallery(request):
    return render(request, 'home/gallery.html')
