from django.urls import path
from . import views

urlpatterns = [
    path('signup/', views.signup_view, name='signup'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('', views.home, name='home'),
    path('request/new/', views.create_request, name='create_request'),
    path('request/<int:request_id>/respond/', views.add_response, name='add_response'),
    path('request/<int:request_id>/responses/', views.view_responses, name='view_responses'),
    path('vendor/dashboard/', views.vendor_dashboard, name='vendor_dashboard'),
    path('vendor/respond/<int:request_id>/', views.add_response, name='add_response'),
    path('follow-up/<int:request_id>/', views.follow_up_view, name="follow_up"),
]
