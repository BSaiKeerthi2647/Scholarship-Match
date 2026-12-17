from django.contrib import admin
from django.urls import path
from scholarships import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('scholarships/', views.scholarship_list, name='scholarship_list'),
    path('eligibility/', views.eligibility_checker, name='eligibility_checker'),
]