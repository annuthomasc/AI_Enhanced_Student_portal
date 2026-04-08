from django.urls import path
from .import views
from django.contrib.auth import views as auth_views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('', views.Home, name='home'),
    path('about/', views.Aboutus, name='about'),
    path('contact/', views.Contact, name='contact'),
    path('register/', views.register, name='register'),
    path('login/', views.Login, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('studentdash/', views.StudentDashboard, name='studentdash'),
    path('sendemail/', views.TaskEmailSend, name='sendemail'),
    path('reset-password/', views.CustomPasswordResetView.as_view(), name='password_reset'),
    path('password_reset_done/', views.password_reset_done, name='password_reset_done'),
    path('password_reset_confirm/<uidb64>/<token>/', auth_views.PasswordResetConfirmView.as_view(), name='password_reset_confirm'),
    path('password_reset_complete/', views.password_reset_complete, name='password_reset_complete'),
    path('edit_profile/', views.edit_profile, name='edit_profile'),
    path('password_change/',views.password_change, name='password_change'),
    path('remove_course/', views.remove_course, name='remove_course'),
    path('confirm/<int:user_id>/', views.confirm_registration, name='confirm_registration'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)