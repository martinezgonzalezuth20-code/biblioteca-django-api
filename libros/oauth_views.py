from django.conf import settings

# En google_oauth_callback (línea ~45)
# Reemplaza la redirect_uri hardcodeada por:
redirect_uri = getattr(settings, 'OAUTH_REDIRECT_URI', 'http://127.0.0.1:8000/api/auth/google/callback/')

token_data = {
    'code': code,
    'client_id': google_config['client_id'],
    'client_secret': google_config['secret'],
    'redirect_uri': redirect_uri,  # ← Usar variable dinámica
    'grant_type': 'authorization_code'
}

# En google_oauth_redirect (línea ~160)
# Hacer lo mismo:
redirect_uri = getattr(settings, 'OAUTH_REDIRECT_URI', 'http://127.0.0.1:8000/api/auth/google/callback/')

auth_url = (
    'https://accounts.google.com/o/oauth2/v2/auth'
    f'?client_id={google_config["client_id"]}'
    f'&redirect_uri={redirect_uri}'  # ← Usar variable dinámica
    f'&scope={" ".join(scopes)}'
    '&response_type=code'
    '&access_type=offline'
    '&prompt=consent'
)