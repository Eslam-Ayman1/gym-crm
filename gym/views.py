from django.shortcuts import render, redirect, get_object_or_404
from .forms import UserLoginForm, UserRegistrationForm, MemberForm, PlanForm, SubscriptionForm
from django.contrib.auth import logout as auth_logout, login as auth_login
from django.contrib.auth.decorators import login_required
from .models import Member, MembershipPlan, Subscription
from datetime import date


# Home page
def index(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    return render(request, 'pages/index.html')


# Authentication views
# User registration
def register(request):
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserRegistrationForm()
    return render(request, 'pages/register.html', {'form': form})


def login(request):
    if request.method == 'POST':
        form = UserLoginForm(request, data=request.POST)
        if form.is_valid():
            auth_login(request, form.get_user())
            return redirect('dashboard')
    else:
        form = UserLoginForm()

    return render(request, 'pages/login.html', {'form': form})

def logout(request):
    auth_logout(request)
    return redirect('pages/index.html')


# dashboard view
@login_required(login_url='login')
def dashboard(request):
    members_count = Member.objects.count()
    plans_count = MembershipPlan.objects.count()
    subscriptions_count = Subscription.objects.count()

    recent_members = Member.objects.order_by('-id')[:5]
    active_subscriptions = Subscription.objects.filter(end_date__gte=date.today())

    return render(request, 'pages/dashboard.html', {
        'members_count': members_count,
        'plans_count': plans_count,
        'subscriptions_count': subscriptions_count,
        'recent_members': recent_members,
        'active_subscriptions': active_subscriptions,
    })



# Member management views

# Member list
@login_required(login_url='login')
def member_list(request):
    members = Member.objects.all()
    return render(request, 'members/list.html', {
        'members': members
    })

# Create member
@login_required(login_url='login')
def member_create(request):
    form = MemberForm(request.POST or None)

    if form.is_valid():
        form.save()
        return redirect('members')

    return render(request, 'members/form.html', {'form': form})

# Update member
@login_required(login_url='login')
def member_update(request, pk):
    member = get_object_or_404(Member, pk=pk)
    form = MemberForm(request.POST or None, instance=member)

    if form.is_valid():
        form.save()
        return redirect('members')

    return render(request, 'members/form.html', {'form': form})

# Delete member
@login_required(login_url='login')
def member_delete(request, pk):
    member = get_object_or_404(Member, pk=pk)

    if request.method == "POST":
        member.delete()
        next_url = request.GET.get('next')
        if next_url:
            return redirect(next_url)

    return redirect('members')


def plan_list(request):
    plans = MembershipPlan.objects.all()
    return render(request, 'plans/list.html', {'plans': plans})

def plan_create(request):
    form = PlanForm(request.POST or None)

    if form.is_valid():
        form.save()
        return redirect('plans')

    return render(request, 'plans/form.html', {'form': form})

def plan_update(request, pk):
    plan = get_object_or_404(MembershipPlan, pk=pk)
    form = PlanForm(request.POST or None, instance=plan)

    if form.is_valid():
        form.save()
        return redirect('plans')

    return render(request, 'plans/form.html', {'form': form})

def plan_delete(request, pk):
    plan = get_object_or_404(MembershipPlan, pk=pk)

    if request.method == "POST":
        plan.delete()
        return redirect('plans')

    return render(request, 'plans/delete.html', {'plan': plan})


def subscription_list(request):
    subscriptions = Subscription.objects.select_related('member', 'plan')
    return render(request, 'subscriptions/list.html', {'subscriptions': subscriptions})

def subscription_create(request):
    form = SubscriptionForm(request.POST or None)

    if form.is_valid():
        form.save()
        return redirect('subscriptions')

    return render(request, 'subscriptions/form.html', {'form': form})

def subscription_update(request, pk):
    sub = get_object_or_404(Subscription, pk=pk)
    form = SubscriptionForm(request.POST or None, instance=sub)

    if form.is_valid():
        form.save()
        return redirect('subscriptions')

    return render(request, 'subscriptions/form.html', {'form': form})

def subscription_delete(request, pk):
    sub = get_object_or_404(Subscription, pk=pk)

    if request.method == "POST":
        sub.delete()
        return redirect('subscriptions')

    return render(request, 'subscriptions/delete.html', {'subscription': sub})