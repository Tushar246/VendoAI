from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from .forms import SignUpForm, LoginForm, ServiceRequestForm, ResponseForm
from .models import ServiceRequest, Response , User
from django.http import HttpResponseForbidden
from django.contrib.auth.forms import AuthenticationForm
from .utils import get_follow_up_questions

def signup_view(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.role = form.cleaned_data['role']  
            user.save()
            return redirect('login')
    else:
        form = SignUpForm()
    return render(request, 'accounts/signup.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)

            
            if user.role == 'vendor':
                return redirect('vendor_dashboard')
            else:
                return redirect('home')
    else:
        form = AuthenticationForm()
    return render(request, 'accounts/login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('login')

@login_required
def home(request):
    requests = ServiceRequest.objects.all().order_by("-created_at")
    return render(request, "accounts/home.html", {"requests": requests})

@login_required
def create_request(request):
    if request.method == "POST":
        form = ServiceRequestForm(request.POST)
        if form.is_valid():
            # Use form.cleaned_data and create object
            title = form.cleaned_data['title']
            description = form.cleaned_data['description']

            # get follow-up Qs and store them as dict question -> "" (empty answer)
            questions = get_follow_up_questions(title)
            follow_up_dict = {q: "" for q in questions}

            sr = form.save(commit=False)
            sr.customer = request.user
            sr.follow_up_data = follow_up_dict
            sr.save()

            return redirect("follow_up", request_id=sr.id)
    else:
        form = ServiceRequestForm()

    return render(request, "accounts/create_request.html", {"form": form})

@login_required
def add_response(request, request_id):
    service_request = get_object_or_404(ServiceRequest, id=request_id)
    if request.method == "POST":
        form = ResponseForm(request.POST)
        if form.is_valid():
            resp = form.save(commit=False)
            resp.vendor = request.user
            resp.request = service_request
            resp.save()
            return redirect("home")
    else:
        form = ResponseForm()
    return render(request, "accounts/add_response.html", {"form": form, "request_obj": service_request})


@login_required
def view_responses(request, request_id):
    service_request = get_object_or_404(ServiceRequest, id=request_id)
    responses = service_request.responses.all()

    
    if request.method == "POST":
        form = ResponseForm(request.POST)
        if form.is_valid():
            resp = form.save(commit=False)
            resp.vendor = request.user
            resp.request = service_request
            resp.save()
            return redirect("view_responses", request_id=request_id)
    else:
        form = ResponseForm()

    return render(
        request,
        "accounts/view_responses.html",
        {"service_request": service_request, "responses": responses, "form": form},
    )


@login_required
def vendor_dashboard(request):
    if request.user.role != "vendor":
        return redirect("home")  

    from .models import ServiceRequest
    requests = ServiceRequest.objects.all().order_by("-created_at")
    return render(request, "accounts/vendor_dashboard.html", {"requests": requests})

def follow_up_view(request, request_id):
    sr = ServiceRequest.objects.get(id=request_id)

    if request.method == "POST":
        for q in sr.follow_up_data.keys():
            sr.follow_up_data[q] = request.POST.get(q, "")
        sr.save()
        return redirect("home")

    return render(request, "accounts/follow_up.html", {"sr": sr})
