from functools import wraps

from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect


def role_required(*roles):
    def decorator(view_func):
        @login_required(login_url='accounts:login')
        @wraps(view_func)
        def wrapped(request, *args, **kwargs):
            if request.user.role not in roles:
                if request.user.role == 'PATIENT':
                    return redirect('patients:dashboard')
                if request.user.role == 'DOCTOR':
                    return redirect('doctors:dashboard')
                return redirect('admin_panel:dashboard')
            return view_func(request, *args, **kwargs)
        return wrapped
    return decorator