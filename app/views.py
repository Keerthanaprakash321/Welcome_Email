from django.shortcuts import render, redirect
from django.core.mail import send_mail
from django.conf import settings

from .forms import RegistrationForm

def register(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)

        if form.is_valid():
            user = form.save()

            # Send Welcome Email
            subject = "Welcome to Our Platform"
            message = f"Hello {user.name}, Thank you for visiting my site."
            from_email = settings.DEFAULT_FROM_EMAIL
            recipient_list = [user.email]

            send_mail(subject, message, from_email, recipient_list)

            return redirect('success')

    else:
        form = RegistrationForm()

    return render(request, 'register.html', {'form': form})


def success(request):
    return render(request, 'success.html')
