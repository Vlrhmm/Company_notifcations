from django.shortcuts import redirect
from django.contrib.auth.decorators import login_required

# def allowed_groups(allowed_groups=[]):
#     def decorator(view_func):
#         @login_required
#         def wrapper(request, *args, **kwargs):
#             if request.user.groups.filter(name__in=allowed_groups).exists():
#                 return view_func(request, *args, **kwargs)
#             return redirect("notification_list")
#         return wrapper
#     return decorator
