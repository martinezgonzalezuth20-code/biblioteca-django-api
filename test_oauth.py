import requests

# Configuración
TOKEN_URL = 'http://127.0.0.1:8000/o/token/'
API_URL = 'http://127.0.0.1:8000/api/libros/'

CLIENT_ID = 'tu_client_id_aqui'
CLIENT_SECRET = 'tu_client_secret_aqui'
USERNAME = 'admin'
PASSWORD = 'tu_password'

print("=== Obteniendo Token OAuth 2.0 ===")

# Obtener token
response = requests.post(TOKEN_URL, data={
    'grant_type': 'password',
    'username': 'admin',
    'password': 'admin123',
    'client_id': 'NOS2STJ4uY5YimGpYqGm8K5MXcM545qanl8Zkvj7',
    'client_secret': 'DkGKKAmyGsLrQBoOsEm3Q0QUxryOoPH7xB9jdP1zlikxeSee9NYRWnsJ5GGcDKwwEDmlKMKbkGxSEfmwPoIZS2EdKXL2oJGXCbugbYL5yFrvUBJys42SftfJp7Soa0vl',
    'scope': 'read write'
})

if response.status_code == 200:
    token_data = response.json()
    access_token = token_data['access_token']
    
    print(f"✅ Token obtenido: {access_token[:50]}...")
    
    # Usar token para acceder a API
    headers = {'Authorization': f'Bearer {access_token}'}
    api_response = requests.get(API_URL, headers=headers)
    
    print(f"Status Code: {api_response.status_code}")
    print(f"Data: {api_response.json()}")
else:
    print(f"❌ Error: {response.status_code}")
    print(response.json())