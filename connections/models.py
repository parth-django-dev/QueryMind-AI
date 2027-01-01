from django.db import models
from django.conf import settings
from workspaces.models import Workspace
from django.core.validators import MinValueValidator, MaxValueValidator
import uuid
from .services.encryption import encrypt_password, decrypt_password

class DatabaseConnection(models.Model):
    class DatabaseType(models.TextChoices):
        POSTGRESQL = 'postgresql', 'PostgreSQL'
        MYSQL = 'mysql', 'MySQL'

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    workspace = models.ForeignKey(Workspace, related_name="database_connections", on_delete=models.CASCADE)
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, related_name="created_connections", on_delete=models.SET_NULL)
    name = models.CharField(max_length=100)
    database_type = models.CharField(max_length=20, choices=DatabaseType.choices)
    host = models.CharField(max_length=255)
    port = models.PositiveIntegerField(validators=[MinValueValidator(1), MaxValueValidator(65535)])
    database_name = models.CharField(max_length=100)
    username = models.CharField(max_length=100)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    encrypted_password = models.TextField(editable=False)
    
    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['workspace','name'], name='unique_workspace_connection_name'
            )
        ]
        
    def __str__(self):
        return f'{self.name} ({self.get_database_type_display()})'


    def set_password(self, raw_password: str):
        self.encrypted_password = encrypt_password(raw_password)
        
    def get_password(self) -> str:
        return decrypt_password(self.encrypted_password)