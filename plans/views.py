from django.http import HttpResponse
from django.contrib.auth.decorators import login_required

def plan_list(request):
    return HttpResponse('<h1>Membership Plans</h1><a href="/">Home</a>')

@login_required
def enroll_plan(request, plan_id):
    return HttpResponse(f'<h1>Enroll in Plan {plan_id}</h1><a href="/plans/">Back to Plans</a>')
