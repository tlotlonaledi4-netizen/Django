from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('report/', views.report_issue, name='report_issue'),
    path('issues/', views.issue_list, name='issue_list'),
    path('issues/<int:issue_id>/', views.issue_detail, name='issue_detail'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
]
