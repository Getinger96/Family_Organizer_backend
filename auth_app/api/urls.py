from django.urls import path
from .views import RegistrationView, LoginParentView, ChildView

urlpatterns = [
    path('register/', RegistrationView.as_view(), name='register'),
    path('login/', LoginParentView.as_view(), name='login-parent'),
    path('child/<int:pk>/', ChildView.as_view(), name='child-details'),
]