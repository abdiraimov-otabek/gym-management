from django.urls import path
from . import views

app_name = 'tenants'

urlpatterns = [
    path('', views.tenant_list, name='tenant_list'),
    path('create/', views.create_tenant, name='create_tenant'),
    path('<slug:tenant_slug>/', views.tenant_detail, name='tenant_detail'),
    path('<slug:tenant_slug>/edit/', views.edit_tenant, name='edit_tenant'),
    path('<slug:tenant_slug>/delete/', views.delete_tenant, name='delete_tenant'),
    path('<slug:tenant_slug>/dashboard/', views.tenant_dashboard, name='tenant_dashboard'),
]
