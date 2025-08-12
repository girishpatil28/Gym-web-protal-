from django.http import HttpResponse

def trainer_list(request):
    return HttpResponse('<h1>Our Trainers</h1><a href="/">Home</a>')

def trainer_detail(request, trainer_id):
    return HttpResponse(f'<h1>Trainer {trainer_id} Details</h1><a href="/trainer/">Back to Trainers</a>')
