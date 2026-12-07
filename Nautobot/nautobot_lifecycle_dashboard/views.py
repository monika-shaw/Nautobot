from django.shortcuts import render


def dashboard(request):

    context = {
        "message": "Welcome to Device Lifecycle Dashboard"
    }

    return render(
        request,
        "nautobot_lifecycle_dashboard/dashboard.html",
        context
    )