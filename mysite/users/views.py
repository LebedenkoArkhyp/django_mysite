from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.shortcuts import render, redirect
from django.contrib.auth import login
from .forms import NewUserForm
from .models import Profile


def register(request):
    if request.method == 'POST':
        form = NewUserForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('myapp:index')
    else:
        form = NewUserForm()

    return render(request, 'users/register.html', {'form': form})


@login_required
def profile(request):

    if request.method == "POST":
        contact_number = request.POST.get("number")
        image = request.FILES.get("upload")

        if contact_number and image:
            profile, created = Profile.objects.get_or_create(
                user=request.user
            )

            profile.contact_number = contact_number
            profile.image = image
            profile.save()

            return redirect("users:profile")

    profile = Profile.objects.filter(user=request.user).first()

    return render(
        request,
        "users/profile.html",
        {"profile": profile}
    )

def sellerprofile(request, id):
    seller = User.objects.get(id=id)
    context = {
        "seller": seller,
    }

    return render(request, 'users/sellerprofile.html', context)









