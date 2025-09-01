from django.urls import path
from .views import (
    ProjectListView,
    ProjectDetailView,
    ProjectCreateView,
    ProjectUpdateView,
    delete_project,
    ContactView
)
from django.contrib.auth.views import LoginView, LogoutView

urlpatterns = [
    path('', ProjectListView.as_view(), name='project-list'),                  # Home page
    path('project/<int:pk>/', ProjectDetailView.as_view(), name='project-detail'),  # Detail page
    path('project/add/', ProjectCreateView.as_view(), name='add-project'),     # Add project
    path('project/<int:pk>/edit/', ProjectUpdateView.as_view(), name='update-project'),  # Edit
    path('project/<int:pk>/delete/', delete_project, name='delete-project'),  # Delete
    path('contact/', ContactView.as_view(), name='contact'),                   # Contact form
    path('login/', LoginView.as_view(template_name='portfolio/login.html'), name='login'),
    path('logout/',LogoutView.as_view(next_page='/'),name='logout'),
   

]

