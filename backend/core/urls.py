from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from .views import *

urlpatterns = [
    # Auth
    path('token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    # Roles / Users
    path('roles/', RoleListCreateView.as_view(), name='role_list_create'),
    path('roles/<int:pk>/', RoleDetailView.as_view(), name='role_detail'),

    path('users/', UserListCreateView.as_view(), name='user_list_create'),
    path('users/<int:pk>/', UserDetailView.as_view(), name='user_detail'),

    # Properties & Units
    path('properties/', PropertyListCreateView.as_view(), name='property_list_create'),
    path('properties/<int:pk>/', PropertyDetailView.as_view(), name='property_detail'),

    path('units/', UnitListCreateView.as_view(), name='unit_list_create'),
    path('units/<int:pk>/', UnitDetailView.as_view(), name='unit_detail'),

    # Tenancies
    path('tenancies/', TenancyListCreateView.as_view(), name='tenancy_list_create'),
    path('tenancies/<int:pk>/', TenancyDetailView.as_view(), name='tenancy_detail'),

    # Payments
    path('payments/', PaymentListCreateView.as_view(), name='payment_list_create'),
    path('payments/<int:pk>/', PaymentDetailView.as_view(), name='payment_detail'),

    # Maintenance
    path('maintenance/', MaintenanceListCreateView.as_view(), name='maintenance_list_create'),
    path('maintenance/<int:pk>/', MaintenanceDetailView.as_view(), name='maintenance_detail'),

    # Messages
    path('messages/', MessageListCreateView.as_view(), name='message_list_create'),
    path('messages/<int:pk>/', MessageDetailView.as_view(), name='message_detail'),

    # Audit & Settings
    path('audit-logs/', AuditListView.as_view(), name='audit_logs'),
    path('settings/', SettingsRetrieveUpdateView.as_view(), name='settings'),
]
