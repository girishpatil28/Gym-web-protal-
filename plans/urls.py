from django.urls import path
from . import views

urlpatterns = [
    path('', views.plan_list, name='plan_list'),
    path('enroll/<int:plan_id>/', views.enroll_plan, name='enroll_plan'),
]
