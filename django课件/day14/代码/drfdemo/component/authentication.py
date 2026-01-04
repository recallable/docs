from rest_framework import authentication
from django.contrib.auth import get_user_model


"""
drf中所有的认证类必须直接或间接继承于authentication.BaseAuthentication类。
"""


class CustomAuthentication(authentication.BaseAuthentication):
    def authenticate(self, request):
        User = get_user_model()

        user_id = request.query_params.get('user')
        password = request.query_params.get('password')

        if user_id is None or password is None:
            return None
        try:
            user = User.objects.get(pk=user_id)
        except User.DoesNotExist:
            return None

        ret = user.check_password(password)
        if ret is False:
            return None
        return (user, None)
