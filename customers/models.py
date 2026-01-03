from django.db import models
from django_tenants.models import TenantMixin, DomainMixin

class Client(TenantMixin):
    name = models.CharField(max_length=50)
    paid_until = models.DateTimeField(null=True, blank=True)
    on_trial = models.BooleanField(default=True)
    created_on = models.DateTimeField(auto_now_add=True)
    
    auto_create_schema = True
    
class Domain(DomainMixin):
    pass
