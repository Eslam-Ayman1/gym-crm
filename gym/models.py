from django.db import models
from datetime import date

# Member
class Member(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)

    phone = models.CharField(max_length=20, unique=True)
    email = models.EmailField(blank=True, null=True)

    gender = models.CharField(
        max_length=10,
        choices=[('male', 'Male'), ('female', 'Female')]
    )

    date_of_birth = models.DateField(blank=True, null=True)

    address = models.CharField(max_length=255, blank=True, null=True)

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"

    def __str__(self):
        return self.full_name
    
# MembershipPlan
class MembershipPlan(models.Model):
    name = models.CharField(max_length=50)
    description = models.TextField(blank=True, null=True)

    duration_days = models.PositiveIntegerField()

    price = models.DecimalField(max_digits=8, decimal_places=2)

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
    
# Subscription
class Subscription(models.Model):
    member = models.ForeignKey(Member, on_delete=models.CASCADE, related_name="subscriptions")
    plan = models.ForeignKey(MembershipPlan, on_delete=models.PROTECT)

    start_date = models.DateField()
    end_date = models.DateField()

    price_paid = models.DecimalField(max_digits=8, decimal_places=2)

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    @property
    def is_valid(self):
        return self.end_date >= date.today()

    def __str__(self):
        return f"{self.member.full_name} - {self.plan.name}"