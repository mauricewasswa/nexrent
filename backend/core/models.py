from django.contrib.auth.models import AbstractUser
from django.db import models

# ------------------ Role ------------------
class Role(models.Model):
    name = models.CharField(max_length=100, unique=True)

    # Basic user management
    can_add_user = models.BooleanField(default=False)
    can_edit_user = models.BooleanField(default=False)
    can_view_user = models.BooleanField(default=False)
    can_delete_user = models.BooleanField(default=False)

    # Property / Unit / Tenant / Payment / Maintenance / Messaging / Reports / Audit / Settings
    # Property
    can_add_property = models.BooleanField(default=False)
    can_edit_property = models.BooleanField(default=False)
    can_view_property = models.BooleanField(default=False)
    can_delete_property = models.BooleanField(default=False)

    # Unit (rooms)
    can_add_unit = models.BooleanField(default=False)
    can_edit_unit = models.BooleanField(default=False)
    can_view_unit = models.BooleanField(default=False)
    can_delete_unit = models.BooleanField(default=False)

    # Tenancy (tenant records)
    can_add_tenancy = models.BooleanField(default=False)
    can_edit_tenancy = models.BooleanField(default=False)
    can_view_tenancy = models.BooleanField(default=False)
    can_delete_tenancy = models.BooleanField(default=False)

    # Payment
    can_add_payment = models.BooleanField(default=False)
    can_edit_payment = models.BooleanField(default=False)
    can_view_payment = models.BooleanField(default=False)
    can_delete_payment = models.BooleanField(default=False)

    # Maintenance / tickets
    can_add_maintenance = models.BooleanField(default=False)
    can_edit_maintenance = models.BooleanField(default=False)
    can_view_maintenance = models.BooleanField(default=False)
    can_delete_maintenance = models.BooleanField(default=False)
    can_resolve_maintenance = models.BooleanField(default=False)

    # Messages / announcements
    can_send_message = models.BooleanField(default=False)
    can_view_message = models.BooleanField(default=False)
    can_delete_message = models.BooleanField(default=False)

    # Reports
    can_generate_report = models.BooleanField(default=False)
    can_view_report = models.BooleanField(default=False)
    can_export_report = models.BooleanField(default=False)

    # Audit
    can_view_audit = models.BooleanField(default=False)
    can_export_audit = models.BooleanField(default=False)

    # Settings
    can_update_settings = models.BooleanField(default=False)

    def __str__(self):
        return self.name


# ------------------ User ------------------
class User(AbstractUser):
    email = models.EmailField(unique=True)
    dob = models.DateField(null=True, blank=True)
    address = models.TextField(null=True, blank=True)
    phone = models.CharField(max_length=30, null=True, blank=True)
    picture = models.ImageField(upload_to="profile_pics/", null=True, blank=True)
    role = models.ForeignKey(Role, on_delete=models.SET_NULL, null=True, blank=True)

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["username"]

    def __str__(self):
        return self.email


# ------------------ Property ------------------
class Property(models.Model):
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name="owned_properties")
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    address = models.TextField()
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.address})"


# ------------------ Unit ------------------
class Unit(models.Model):
    property = models.ForeignKey(Property, on_delete=models.CASCADE, related_name="units")
    name = models.CharField(max_length=255)  # e.g., Room 101
    rent_amount = models.DecimalField(max_digits=12, decimal_places=2)
    deposit_amount = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    is_available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.property.name} - {self.name}"


# ------------------ Tenancy ------------------
class Tenancy(models.Model):
    unit = models.ForeignKey(Unit, on_delete=models.CASCADE, related_name="tenancies")
    tenant = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name="tenancies")
    start_date = models.DateField()
    end_date = models.DateField(null=True, blank=True)
    active = models.BooleanField(default=True)
    balance = models.DecimalField(max_digits=12, decimal_places=2, default=0)

    def __str__(self):
        return f"{self.tenant} in {self.unit}"


# ------------------ Payment ------------------
class Payment(models.Model):
    tenancy = models.ForeignKey(Tenancy, on_delete=models.CASCADE, related_name="payments", null=True, blank=True)
    payer = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name="payments_made")
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    reference = models.CharField(max_length=255, blank=True)
    timestamp = models.DateTimeField(auto_now_add=True)
    verified = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.amount} by {self.payer}"


# ------------------ MaintenanceTicket ------------------
class MaintenanceTicket(models.Model):
    property = models.ForeignKey(Property, on_delete=models.CASCADE, related_name="tickets")
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name="tickets_created")
    assigned_to = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name="tickets_assigned")
    title = models.CharField(max_length=255)
    description = models.TextField()
    status = models.CharField(max_length=50, default="open")  # open, in_progress, resolved, closed
    cost = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    resolved_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"{self.title} ({self.status})"


# ------------------ Message ------------------
class Message(models.Model):
    sender = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name="sent_messages")
    recipient = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name="received_messages")
    body = models.TextField()
    is_read = models.BooleanField(default=False)
    sent_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Msg from {self.sender} to {self.recipient}"


# ------------------ AuditLog ------------------
class AuditLog(models.Model):
    action = models.CharField(max_length=255)
    actor = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name="audit_actions")
    meta = models.JSONField(default=dict, blank=True)
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.timestamp} - {self.action}"


# ------------------ Settings (singleton-ish) ------------------
class Settings(models.Model):
    site_name = models.CharField(max_length=255, default="NEXPA Rentals")
    default_rent_due_day = models.IntegerField(default=1)  # day of month
    maintenance_mode = models.BooleanField(default=False)

    def __str__(self):
        return self.site_name
