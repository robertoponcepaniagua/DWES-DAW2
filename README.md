# DWES-DAW2

DESARROLLO WEB EN ENTORNO SERVIDOR - ROBERTO PONCE PANIAGUA 2DAW

## Arrancar DJANGO
```
python manage.py runserver
```

## Configurar el entorno virtual

Desde la carpeta del proyecto, crea el entorno virtual la primera vez:

```bash
python3 -m venv .venv
```

Cada vez que abras una terminal, activa el entorno y comprueba qué `pip` estás usando:

```bash
source .venv/bin/activate
python -m pip --version
```

Comprueba que la ruta mostrada contiene `DWES-DAW2/.venv/`.

Si el proyecto tiene un archivo `requirements.txt`, instala sus dependencias:

```bash
python -m pip install -r requirements.txt
```

Para instalar un paquete concreto, sustituye `nombre-del-paquete` por su nombre:

```bash
python -m pip install nombre-del-paquete
```

Cuando termines, desactiva el entorno:

```bash
deactivate
```

## Buscar bares con GET

El formulario de la cabecera envía `q` a la ruta `{% url 'buscar' %}`. El de la página de búsqueda apunta a la misma ruta y añade `barrio`. Django ejecuta la misma vista en ambos casos porque la ruta es la misma. La vista lee los filtros de `request.GET` y pasa los resultados y los valores elegidos a la plantilla.

El término busca coincidencias parciales en el nombre y la especialidad, incluso sin tildes o con otras mayúsculas. Elegir solo un barrio muestra todos sus bares. Al combinar ambos filtros, cada resultado debe cumplir los dos. Con los campos vacíos o solo espacios se muestra toda la guía.

Arranca el servidor con `python manage.py runserver` y ejecuta estas comprobaciones en otra terminal:

```bash
url='http://127.0.0.1:8000/bares/buscar/'
curl -fsS "$url" | grep -c '<li>'                                      # 4
curl -fsS "$url?q=CASA" | grep -i 'casa felipe'
curl -fsS "$url?q=xyz" | grep -i 'ningún'
curl -fsS "$url?q=%20%20" | grep -c '<li>'                             # 4
curl -fsS "$url?q=choco" | grep '<li>'                                 # El Faro y Mesón del Aprestador
curl -fsSG "$url" --data-urlencode 'q=choco' --data-urlencode 'barrio=El Pópulo' | grep '<li>'  # Solo El Faro
curl -fsSG "$url" --data-urlencode 'barrio=La Viña' | grep '<li>'       # Casa Felipe y Bar Cañailla
```
