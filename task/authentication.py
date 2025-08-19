import base64
from django.conf import settings
from rest_framework import authentication, exceptions
from django.contrib.auth.models import User

class BasicAuthentication(authentication.BaseAuthentication):
    def authenticate(self, request):
        auth_header = request.META.get('HTTP_AUTHORIZATION', '')
        
        # Si no hay header de autorización, devolvemos None para que DRF
        # continúe con otros métodos de autenticación y finalmente devuelva 401
        if not auth_header.startswith('Basic '):
            return None
            
        try:
            encoded_credentials = auth_header.split(' ')[1]
            decoded_credentials = base64.b64decode(encoded_credentials).decode('utf-8')
            username, password = decoded_credentials.split(':')
        except:
            raise exceptions.AuthenticationFailed('Credenciales inválidas')
        
        if username in settings.BASIC_AUTH_CREDENTIALS and settings.BASIC_AUTH_CREDENTIALS[username] == password:
            user = User(username=username)
            return (user, None)
        else:
            raise exceptions.AuthenticationFailed('Usuario o contraseña incorrectos')