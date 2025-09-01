from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import ListView, DetailView, CreateView, UpdateView
from django.urls import reverse_lazy
from .models import Project, ContactMessage
from .forms import ProjectForm, ContactForm
from django.contrib import messages

# List all projects
class ProjectListView(ListView):
    model = Project
    template_name = 'portfolio/project_list.html'
    context_object_name = 'projects'

# Project detail
class ProjectDetailView(DetailView):
    model = Project
    template_name = 'portfolio/project_detail.html'

# Add project
class ProjectCreateView(CreateView):
    model = Project
    form_class = ProjectForm
    template_name = 'portfolio/project_form.html'
    success_url = reverse_lazy('project-list')

# Edit project
class ProjectUpdateView(UpdateView):
    model = Project
    form_class = ProjectForm
    template_name = 'portfolio/project_form.html'
    success_url = reverse_lazy('project-list')

# Delete project (function-based view)
def delete_project(request, pk):
    project = get_object_or_404(Project, pk=pk)
    if request.method == "POST":
        project.delete()
        return redirect('project-list')
    return render(request, 'portfolio/delete_project.html', {'object': project})

# Contact form
class ContactView(CreateView):
    model = ContactMessage
    form_class = ContactForm
    template_name = 'portfolio/contact.html'
    success_url = reverse_lazy('project-list')

    def form_valid(self, form):
        messages.success(self.request, "Your message has been sent!")
        return super().form_valid(form)

from django.views.generic import ListView
from .models import Project

class ProjectListView(ListView):
    model = Project
    template_name = 'portfolio/project_list.html'
    context_object_name = 'projects'

    
from django.contrib.auth import logout
from django.shortcuts import redirect

def logout_view(request):
    logout(request)
    return redirect('project-list')  # Redirect to home page
