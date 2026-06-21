from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User
from .models import Member, MembershipPlan, Subscription



# User registration form
class UserRegistrationForm(UserCreationForm):

    class Meta:
        model = User
        fields = ['username', 'password1', 'password2']
        
# User login form
class UserLoginForm(AuthenticationForm):
    class Meta:
        model = User
        fields = ['username', 'password']
        
# Member form
class MemberForm(forms.ModelForm):
    class Meta:
        model = Member
        fields = '__all__'
        
# Membership plan form
class PlanForm(forms.ModelForm):
    class Meta:
        model = MembershipPlan
        fields = '__all__'
        
# Subscription form
class SubscriptionForm(forms.ModelForm):
    class Meta:
        model = Subscription
        fields = '__all__'