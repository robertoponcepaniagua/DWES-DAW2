from django.http import HttpResponse, HttpResponseNotFound, HttpResponseNotAllowed
from django.shortcuts import render, redirect
from . import datos


UN_MES = 60 * 60 * 24 * 30

BARRIOS = ("La Viña", "El Pópulo", "Santa María")


def portada(request):
    barrio = request.COOKIES.get("barrio", "")

    if barrio not in BARRIOS:
        barrio = ""

    try:
        visitas = int(request.COOKIES.get("visitas", "0"))
    except ValueError:
        visitas = 0

    visitas += 1

    contexto = {
        "bares": datos.listar_bares(),
        "barrios": BARRIOS,
        "barrio": barrio,
        "bares_barrio": datos.bares_por_barrio(barrio),
        "visitas": visitas,
    }

    respuesta = render(request, "bares/portada.html", contexto)

    respuesta.set_cookie(
        "visitas",
        visitas,
        max_age=UN_MES,
        httponly=True,
        samesite="Lax"
    )

    return respuesta


def listado(request):
    contexto = {
        "bares": datos.listar_bares()
    }
    return render(request, "bares/listado.html", contexto)


def acerca(request):
    return HttpResponse(
        "<p>Esta guía la escribo yo para la actividad 1. "
        "Está hecha con Python y Django, y los datos de los bares son de mentira.</p>"
    )


def inspector(request):
    return HttpResponse(
        f"method: {request.method}\n"
        f"path: {request.path}\n"
        f"GET: {dict(request.GET)}\n"
        f"navegador: {request.headers.get('User-Agent', 'desconocido')}\n"
        f"IP: {request.META.get('REMOTE_ADDR', 'desconocida')}\n"
        f"Host: {request.headers.get('Host', 'desconocido')}\n",
        content_type="text/plain; charset=utf-8",
    )


def buscar(request):
    termino = request.GET.get("q", "").strip()
    barrio = request.GET.get("barrio", "").strip()

    contexto = {
        "q": termino,
        "barrio": barrio,
        "barrios": datos.listar_barrios(),
        "resultados": datos.buscar_bares(termino, barrio),
    }

    return render(request, "bares/buscar.html", contexto)


def detalle(request, pk):
    bar = datos.obtener_bar(pk)

    if bar is None:
        return HttpResponseNotFound(
            "No hay ningún bar con ese identificador."
        )

    otros_bares = [
        otro
        for otro in datos.bares_por_barrio(bar["barrio"])
        if otro["id"] != bar["id"]
    ]

    return render(
        request,
        "bares/detalle.html",
        {"bar": bar, "otros_bares": otros_bares},
    )


def plato(request, pk):
    return HttpResponse(f"El plato estrella del bar {pk}")


def validar_sugerencia(valores):
    errores = []

    if valores["nombre"] == "":
        errores.append("Escribe el nombre del bar.")

    if valores["barrio"] not in BARRIOS:
        errores.append("Elige un barrio de la lista.")

    try:
        precio = float(valores["precio"].replace(",", "."))
    except ValueError:
        precio = None

    if precio is None or not 1 <= precio <= 100:
        errores.append("El precio medio debe ser un número entre 1 y 100.")

    return errores


def sugerir(request):
    valores = {
        "nombre": "",
        "barrio": "",
        "precio": "",
        "comentario": ""
    }

    errores = []
    resumen = None

    if request.method == "POST":
        valores["nombre"] = request.POST.get("nombre", "").strip()
        valores["barrio"] = request.POST.get("barrio", "").strip()
        valores["precio"] = request.POST.get("precio", "").strip()
        valores["comentario"] = request.POST.get("comentario", "").strip()

        errores = validar_sugerencia(valores)

        if not errores:
            resumen = {
                "nombre": valores["nombre"],
                "barrio": valores["barrio"],
                "precio": float(valores["precio"].replace(",", ".")),
            }

    contexto = {
        "valores": valores,
        "errores": errores,
        "resumen": resumen,
        "barrios": BARRIOS,
    }

    return render(request, "bares/sugerir.html", contexto)


def elegir_barrio(request):
    if request.method != "POST":
        return HttpResponseNotAllowed(["POST"])

    barrio = request.POST.get("barrio", "")

    respuesta = redirect("portada")

    if barrio in BARRIOS:
        respuesta.set_cookie(
            "barrio",
            barrio,
            max_age=UN_MES,
            httponly=True,
            samesite="Lax"
        )
    else:
        respuesta.delete_cookie("barrio")

    return respuesta