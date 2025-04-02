from django.urls import path,include
from auth_app import views

urlpatterns = [
    path('login/', views.login_view,name="login"),
    path('signup/', views.signup_view,name="signup"),
    path('logoutbabe/', views.logout_view,name="logout"),
]

