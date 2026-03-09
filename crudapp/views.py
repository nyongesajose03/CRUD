from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.views.generic import ListView, CreateView, UpdateView, DeleteView, DetailView
from django.urls import reverse_lazy
from .models import User
from .forms import UserForm

class UserListView(ListView):
    model = User
    template_name = 'Listingpage.html'
    context_object_name = 'records'
    paginate_by = 10  # Add pagination

class UserCreateView(CreateView):
    model = User
    form_class = UserForm
    template_name = 'Add.html'
    success_url = reverse_lazy('crudapp:user_list')
    
    def form_valid(self, form):
        messages.success(self.request, 'User created successfully!')
        return super().form_valid(form)
    
    def form_invalid(self, form):
        messages.error(self.request, 'Please correct the errors below.')
        return super().form_invalid(form)

class UserUpdateView(UpdateView):
    model = User
    form_class = UserForm
    template_name = 'Edit.html'
    success_url = reverse_lazy('crudapp:user_list')
    
    def form_valid(self, form):
        messages.success(self.request, 'User updated successfully!')
        return super().form_valid(form)
    
    def form_invalid(self, form):
        messages.error(self.request, 'Please correct the errors below.')
        return super().form_invalid(form)

class UserDeleteView(DeleteView):
    model = User
    template_name = 'Delete.html'
    success_url = reverse_lazy('crudapp:user_list')
    
    def delete(self, request, *args, **kwargs):
        messages.success(self.request, 'User deleted successfully!')
        return super().delete(request, *args, **kwargs)

class UserDetailView(DetailView):
    model = User
    template_name = 'View.html'
    context_object_name = 'user'

# Legacy function views for compatibility, but prefer class-based
def user_list(request):
    return UserListView.as_view()(request)

def AddUser(request):
    return UserCreateView.as_view()(request)

def EditUser(request, id):
    return UserUpdateView.as_view()(request, pk=id)

def DeleteUser(request, eid):
    return UserDeleteView.as_view()(request, pk=eid)

def ViewUser(request, eid):
    return UserDetailView.as_view()(request, pk=eid)