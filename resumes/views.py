from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView, LogoutView
from django.http import HttpResponse
from django.template.loader import render_to_string
from xhtml2pdf import pisa
from django.contrib import messages

from .forms import RegisterForm, ResumeForm, ExperienceFormSet, EducationFormSet
from .models import Resume


def home(request):
    """
    Renders the home page.
    """
    return render(request, 'resumes/home.html')


class UserLoginView(LoginView):
    """
    Displays the login form and handles the login action.
    """
    template_name = 'resumes/login.html'
    next_page = 'dashboard'


class UserLogoutView(LogoutView):
    """
    Logs out the user and redirects to the home page.
    """
    next_page = '/'


def register(request):
    """
    Handles user registration. On GET, it displays the registration form.
    On POST, it validates the form and creates a new user.
    """
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Registration successful. You can now create your resume.')
            return redirect('dashboard')
    else:
        form = RegisterForm()
    return render(request, 'resumes/register.html', {'form': form})


@login_required
def dashboard(request):
    """
    Displays a list of resumes for the current user.
    """
    resumes = Resume.objects.filter(user=request.user)
    return render(request, 'resumes/dashboard.html', {'resumes': resumes})


@login_required
def resume_form(request, resume_id=None):
    """
    Displays the resume creation/editing form.
    It handles both displaying the form for a GET request and processing the
    form data for a POST request.
    """
    if resume_id:
        resume = get_object_or_404(Resume, id=resume_id, user=request.user)
    else:
        resume = Resume(user=request.user)

    if request.method == 'POST':
        form = ResumeForm(request.POST, instance=resume)
        exp_formset = ExperienceFormSet(request.POST, instance=resume, prefix='exp')
        edu_formset = EducationFormSet(request.POST, instance=resume, prefix='edu')
        if form.is_valid() and exp_formset.is_valid() and edu_formset.is_valid():
            resume = form.save()
            exp_formset.save()
            edu_formset.save()
            messages.success(request, 'Resume saved successfully.')
            return redirect('resume_preview', resume_id=resume.id)
    else:
        form = ResumeForm(instance=resume)
        exp_formset = ExperienceFormSet(instance=resume, prefix='exp')
        edu_formset = EducationFormSet(instance=resume, prefix='edu')

    return render(request, 'resumes/resume_form.html', {
        'form': form,
        'exp_formset': exp_formset,
        'edu_formset': edu_formset,
    })


@login_required
def resume_pdf(request, resume_id):
    """
    Generates and serves the resume as a PDF file.
    """
    resume = get_object_or_404(Resume, id=resume_id, user=request.user)
    skills = [skill.strip() for skill in resume.skills.split(',') if skill.strip()]
    html = render_to_string('resumes/resume_pdf.html', {'resume': resume, 'skills': skills})
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="{resume.name}-resume.pdf"'
    pisa_status = pisa.CreatePDF(html, dest=response)
    if pisa_status.err:
        messages.error(request, 'There was an error generating the PDF.')
        return redirect('resume_preview', resume_id=resume.id)
    return response


@login_required
def resume_preview(request, resume_id):
    """
    Displays a preview of the resume.
    """
    resume = get_object_or_404(Resume, id=resume_id, user=request.user)
    skills = [skill.strip() for skill in resume.skills.split(',') if skill.strip()]
    return render(request, 'resumes/resume_preview.html', {'resume': resume, 'skills': skills})
