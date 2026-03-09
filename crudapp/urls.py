from django.urls import path
from . import views

app_name = 'crudapp'

urlpatterns = [
    path('', views.UserListView.as_view(), name='user_list'),
    path('Add/', views.UserCreateView.as_view(), name='user_add'),
    path('Edit/<int:pk>/', views.UserUpdateView.as_view(), name='user_edit'),
    path('Delete/<int:pk>/', views.UserDeleteView.as_view(), name='user_delete'),
    path('View/<int:pk>/', views.UserDetailView.as_view(), name='user_view'),
]
