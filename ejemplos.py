"""
Script para poblar la base de datos con datos de prueba
Siguiendo las instrucciones: 3 Categorías, 3 Autores y 5 Libros.
"""
import os
import django
from datetime import date

# Configurar Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'biblioteca_project.settings')
django.setup()

from django.contrib.auth.models import User
from libros.models import Autor, Categoria, Libro

def poblar_sistema():
    # 1. Crear Superusuario (para el campo 'creado_por')
    admin, _ = User.objects.get_or_create(
        username='admin', 
        defaults={'is_staff': True, 'is_superuser': True}
    )
    if _: admin.set_password('admin123'); admin.save()

    # 2. Crear CATEGORÍAS (Ficción, Ciencia, Historia)
    print("Creando categorías...")
    cats_nombres = ['Ficción', 'Ciencia', 'Historia']
    categorias = {}
    for nombre in cats_nombres:
        cat, _ = Categoria.objects.get_or_create(
            nombre=nombre, 
            defaults={'descripcion': f'Libros de {nombre}', 'activo': True}
        )
        categorias[nombre] = cat
        print(f"  ✓ Categoría '{nombre}' lista.")

    # 3. Crear AUTORES (3 autores)
    print("\nCreando autores...")
    autores_data = [
        {'nombre': 'Gabriel', 'apellido': 'García Márquez', 'pais_origen': 'Colombia'},
        {'nombre': 'Albert', 'apellido': 'Einstein', 'pais_origen': 'Alemania'},
        {'nombre': 'Yuval Noah', 'apellido': 'Harari', 'pais_origen': 'Israel'},
    ]
    autores_objs = []
    for data in autores_data:
        autor, _ = Autor.objects.get_or_create(
            nombre=data['nombre'], 
            apellido=data['apellido'], 
            defaults={'pais_origen': data['pais_origen'], 'biografia': 'Autor de renombre.'}
        )
        autores_objs.append(autor)
        print(f"  ✓ Autor '{autor}' listo.")

    # 4. Crear LIBROS (5 libros)
    print("\nCreando libros...")
    libros_data = [
        {
            'titulo': 'Cien años de soledad', 'isbn': '9780307474728', 
            'autor': autores_objs[0], 'categoria': categorias['Ficción'],
            'paginas': 471, 'precio': 500.00
        },
        {
            'titulo': 'El amor en los tiempos del cólera', 'isbn': '9780307387738', 
            'autor': autores_objs[0], 'categoria': categorias['Ficción'],
            'paginas': 368, 'precio': 450.00
        },
        {
            'titulo': 'Sapiens: De animales a dioses', 'isbn': '9788415532316', 
            'autor': autores_objs[2], 'categoria': categorias['Historia'],
            'paginas': 496, 'precio': 600.00
        },
        {
            'titulo': 'La teoría de la relatividad', 'isbn': '9788496222511', 
            'autor': autores_objs[1], 'categoria': categorias['Ciencia'],
            'paginas': 160, 'precio': 350.00
        },
        {
            'titulo': 'Homo Deus', 'isbn': '9788491390275', 
            'autor': autores_objs[2], 'categoria': categorias['Historia'],
            'paginas': 480, 'precio': 620.00
        },
    ]

    for data in libros_data:
        libro, _ = Libro.objects.get_or_create(
            isbn=data['isbn'],
            defaults={
                **data,
                'idioma': 'Español',
                'stock': 10,
                'estado': 'Disponible',
                'activo': True,
                'creado_por': admin,
                'fecha_publicacion': date(2000, 1, 1)
            }
        )
        if _: print(f"  ✓ Libro '{libro.titulo}' creado.")

if __name__ == '__main__':
    print("Iniciando carga de datos de prueba...")
    poblar_sistema()
    print("\n🚀 ¡Todo listo! Se han creado las categorías, autores y libros solicitados.")