from django.shortcuts import redirect


def redirect_by_role(user):
    if user.zap.tip == 'K':
        nexturl = 'konobar'
    elif user.zap.tip == 'M':
        nexturl = 'menadzer'
    else:
        nexturl = 'admin'
    return redirect(nexturl)