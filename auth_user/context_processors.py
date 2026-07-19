# context_processors.py
from .models import userImage

def profile_pic(request):
    if request.user.is_authenticated:  # only for logged in user
        pic = userImage.objects.filter(host=request.user).first()
        return {'profile_pic': pic}
    # empty when logged out
    return {}  