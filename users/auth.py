# from rest_framework.authentication import BaseAuthentication
# from rest_framework.exceptions import AuthenticationFailed
# from .token_store import active_token

# class TokenAuthentication(BaseAuthentication):
#     def authenticate(self, request):
#         auth_header = request.headers.get("Authorization")

#         if not auth_header:
#             raise AuthenticationFailed("Authorization header missing")

#         if not auth_header.startswith("Bearer "):
#             raise AuthenticationFailed("Invalid token format")

#         token = auth_header.split(" ")[1]

#         if token != active_token:
#             raise AuthenticationFailed("Invalid or expired token")

#         # Authentication succeeded
#         return (None, None)
from rest_framework.authentication import BaseAuthentication
from rest_framework.exceptions import AuthenticationFailed
from .token_store import active_token

class TokenAuthentication(BaseAuthentication):
    def authenticate(self, request):
        auth_header = request.headers.get("Authorization")

        if not auth_header:
            raise AuthenticationFailed("Authorization header missing")

        if not auth_header.startswith("Bearer "):
            raise AuthenticationFailed("Invalid token format")

        token = auth_header.split(" ")[1]

        if token != active_token:
            raise AuthenticationFailed("Invalid or expired token")

        # Authentication succeeded
        return (None, None)
