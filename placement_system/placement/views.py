from django.shortcuts import render,redirect
from django.db import transaction
from django.contrib import messages
from .models import *
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
import math


def home(request):
    return render(request,'home.html')


def student_register(request):

    if request.method == "POST":

        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip()
        password = request.POST.get('password')
        phone = request.POST.get('phone', '').strip()
        branch = request.POST.get('branch', '').strip()
        cgpa_value = request.POST.get('cgpa', '').strip()

        if not all((name, email, password, phone, branch, cgpa_value)):
            return render(request,'student.html',{'error':'Please fill in all required fields'})

        try:
            cgpa = float(cgpa_value)
        except ValueError:
            return render(request,'student.html',{'error':'Enter a valid CGPA'})

        if not math.isfinite(cgpa):
            return render(request,'student.html',{'error':'Enter a valid CGPA'})

        if User.objects.filter(username=email).exists():
            return render(request,'student.html',{'error':'User exists'})

        with transaction.atomic():
            user = User.objects.create_user(
                username=email,
                password=password
            )

            Student.objects.create(
                user=user,
                name=name,
                email=email,
                phone=phone,
                branch=branch,
                cgpa=cgpa,
                skills=request.POST.get('skills', ''),
                resume=request.FILES.get('resume')
            )

        return redirect('/login/')

    return render(request,'student.html')


def login_view(request):

    if request.method=="POST":

        user = authenticate(
            request,
            username=request.POST['username'],
            password=request.POST['password']
        )

        if user:
            login(request,user)
            return redirect('/dashboard/')

    return render(request,'login.html')


def logout_view(request):
    logout(request)
    return redirect('/login/')


@login_required
def dashboard(request):

    student = Student.objects.get(user=request.user)
    jobs = Job.objects.all()

    return render(request,'dashboard.html',{
        'student':student,
        'jobs':jobs
    })


def company_register(request):

    if request.method=="POST":

        Company.objects.create(
            name=request.POST['name'],
            email=request.POST['email'],
            location=request.POST['location'],
            description=request.POST['description']
        )

        return redirect('/')

    return render(request,'company.html')


def add_job(request):

    companies = Company.objects.all()

    if request.method=="POST":

        Job.objects.create(
            company_id=request.POST.get('company'),
            title=request.POST.get('title'),
            description=request.POST.get('description'),
            eligibility_cgpa=request.POST.get('cgpa'),
            skills_required=request.POST.get('skills'),
            deadline=request.POST.get('deadline')
        )

        return redirect('/jobs/')

    return render(request,'job.html',{
        'companies':companies
    })


def view_jobs(request):

    jobs = Job.objects.all()
    return render(request,'jobs.html',{'jobs':jobs})


@login_required
def apply_job(request,id):

    student = Student.objects.get(user=request.user)
    job = Job.objects.get(id=id)

    if not Application.objects.filter(student=student,job=job).exists():
        Application.objects.create(
            student=student,
            job=job
        )
        messages.success(request, 'Applied successfully. Your application status is Applied.')
    else:
        messages.info(request, 'You have already applied for this job.')

    return redirect('/dashboard/')


def applications(request):

    apps = Application.objects.all()
    return render(request,'applications.html',{'apps':apps})


def shortlist(request,id):

    app = Application.objects.get(id=id)
    app.status = "Shortlisted"
    app.save()

    return redirect('/applications/')


def schedule(request,id):

    app = Application.objects.get(id=id)

    if request.method=="POST":
        app.interview_date = request.POST['date']
        app.save()
        return redirect('/applications/')

    return render(request,'schedule.html',{'app':app})


def publish_result(request,id):

    app = Application.objects.get(id=id)

    if request.method=="POST":

        app.result = request.POST['result']

        if request.FILES.get('offer'):
            app.offer_letter = request.FILES['offer']

        app.save()

        return redirect('/applications/')

    return render(request,'result.html',{'app':app})