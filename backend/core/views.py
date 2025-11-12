from rest_framework import generics, permissions
from .models import *
from .serializers import *
from .permissions import RolePermission

# ---- Roles ----
class RoleListCreateView(generics.ListCreateAPIView):
    queryset = Role.objects.all()
    serializer_class = RoleSerializer
    permission_classes = [permissions.IsAuthenticated, RolePermission]
    permission_scope = 'role'  # role-level permissions (if you add role booleans)


class RoleDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Role.objects.all()
    serializer_class = RoleSerializer
    permission_classes = [permissions.IsAuthenticated, RolePermission]
    permission_scope = 'role'


# ---- Users ----
class UserListCreateView(generics.ListCreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated, RolePermission]
    permission_scope = 'user'


class UserDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated, RolePermission]
    permission_scope = 'user'


# ---- Properties ----
class PropertyListCreateView(generics.ListCreateAPIView):
    queryset = Property.objects.all()
    serializer_class = PropertySerializer
    permission_classes = [permissions.IsAuthenticated, RolePermission]
    permission_scope = 'property'


class PropertyDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Property.objects.all()
    serializer_class = PropertySerializer
    permission_classes = [permissions.IsAuthenticated, RolePermission]
    permission_scope = 'property'


# ---- Units ----
class UnitListCreateView(generics.ListCreateAPIView):
    queryset = Unit.objects.all()
    serializer_class = UnitSerializer
    permission_classes = [permissions.IsAuthenticated, RolePermission]
    permission_scope = 'unit'


class UnitDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Unit.objects.all()
    serializer_class = UnitSerializer
    permission_classes = [permissions.IsAuthenticated, RolePermission]
    permission_scope = 'unit'


# ---- Tenancy ----
class TenancyListCreateView(generics.ListCreateAPIView):
    queryset = Tenancy.objects.all()
    serializer_class = TenancySerializer
    permission_classes = [permissions.IsAuthenticated, RolePermission]
    permission_scope = 'tenancy'  # role booleans named can_add_tenancy etc.


class TenancyDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Tenancy.objects.all()
    serializer_class = TenancySerializer
    permission_classes = [permissions.IsAuthenticated, RolePermission]
    permission_scope = 'tenancy'


# ---- Payments ----
class PaymentListCreateView(generics.ListCreateAPIView):
    queryset = Payment.objects.all()
    serializer_class = PaymentSerializer
    permission_classes = [permissions.IsAuthenticated, RolePermission]
    permission_scope = 'payment'


class PaymentDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Payment.objects.all()
    serializer_class = PaymentSerializer
    permission_classes = [permissions.IsAuthenticated, RolePermission]
    permission_scope = 'payment'


# ---- Maintenance ----
class MaintenanceListCreateView(generics.ListCreateAPIView):
    queryset = MaintenanceTicket.objects.all()
    serializer_class = MaintenanceSerializer
    permission_classes = [permissions.IsAuthenticated, RolePermission]
    permission_scope = 'maintenance'


class MaintenanceDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = MaintenanceTicket.objects.all()
    serializer_class = MaintenanceSerializer
    permission_classes = [permissions.IsAuthenticated, RolePermission]
    permission_scope = 'maintenance'


# ---- Messages ----
class MessageListCreateView(generics.ListCreateAPIView):
    queryset = Message.objects.all()
    serializer_class = MessageSerializer
    permission_classes = [permissions.IsAuthenticated, RolePermission]
    permission_scope = 'message'


class MessageDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Message.objects.all()
    serializer_class = MessageSerializer
    permission_classes = [permissions.IsAuthenticated, RolePermission]
    permission_scope = 'message'


# ---- Audit (read-only) ----
class AuditListView(generics.ListAPIView):
    queryset = AuditLog.objects.all()
    serializer_class = AuditLogSerializer
    permission_classes = [permissions.IsAuthenticated, RolePermission]
    permission_scope = 'audit'


# ---- Settings (singleton) ----
class SettingsRetrieveUpdateView(generics.RetrieveUpdateAPIView):
    queryset = Settings.objects.all()
    serializer_class = SettingsSerializer
    permission_classes = [permissions.IsAuthenticated, RolePermission]
    permission_scope = 'settings'
