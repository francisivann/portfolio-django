import logging
from django.shortcuts import render, redirect
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from .models import Profile, Skill, Project, Education
from .forms import ContactForm

logger = logging.getLogger(__name__)


def get_profile():
    return Profile.objects.first()


def home(request):
    profile = get_profile()
    featured_projects = Project.objects.filter(featured=True)[:6]
    return render(request, 'portfolio/home.html', {
        'profile': profile,
        'featured_projects': featured_projects,
    })


def about(request):
    profile = get_profile()
    return render(request, 'portfolio/about.html', {'profile': profile})


def skills(request):
    profile = get_profile()
    skills_by_category = {}
    for skill in Skill.objects.all():
        cat = skill.get_category_display()
        skills_by_category.setdefault(cat, []).append(skill)
    return render(request, 'portfolio/skills.html', {
        'profile': profile,
        'skills_by_category': skills_by_category,
    })


def projects(request):
    profile = get_profile()
    filter_type = request.GET.get('type', '')
    all_projects = Project.objects.all()
    if filter_type:
        all_projects = all_projects.filter(project_type=filter_type)
    project_types = Project.PROJECT_TYPE_CHOICES
    return render(request, 'portfolio/projects.html', {
        'profile': profile,
        'projects': all_projects,
        'project_types': project_types,
        'active_filter': filter_type,
    })


def education(request):
    profile = get_profile()
    education_list = Education.objects.all()
    return render(request, 'portfolio/education.html', {
        'profile': profile,
        'education_list': education_list,
    })


def contact(request):
    profile = get_profile()
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            msg = form.save()

            # ── Send email notification ──────────────────────────────────────
            host_user = getattr(settings, 'EMAIL_HOST_USER', '')
            recipient = getattr(settings, 'CONTACT_RECIPIENT', '') or host_user

            if host_user and recipient:
                try:
                    send_mail(
                        subject=f'[Portfolio Contact] {msg.subject}',
                        message=(
                            f'You have a new message from your portfolio contact form.\n\n'
                            f'Name   : {msg.name}\n'
                            f'Email  : {msg.email}\n'
                            f'Subject: {msg.subject}\n\n'
                            f'Message:\n{msg.message}'
                        ),
                        from_email=host_user,
                        recipient_list=[recipient],
                        fail_silently=False,
                    )
                    messages.success(request, "Your message was sent! I'll get back to you soon.")
                except Exception as e:
                    logger.error(f'Contact form email failed: {e}')
                    # Message is saved in DB — still confirm receipt
                    messages.warning(request, 'Message received! (Email notification may be delayed.)')
            else:
                messages.success(request, 'Your message has been received!')

            return redirect('contact')
        else:
            messages.error(request, 'Please fill in all fields correctly.')
    else:
        form = ContactForm()

    return render(request, 'portfolio/contact.html', {
        'profile': profile,
        'form': form,
    })
