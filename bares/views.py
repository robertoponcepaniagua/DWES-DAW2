from django.http import HttpResponse, HttpResponseNotFound
from django.utils.html import escape
from django.shortcuts import render
from . import datos


def portada(request):
    contexto = {"bares": datos.listar_bares()}
    return render(request, "bares/portada.html", contexto)


def listado(request):
    contexto = {"bares": datos.listar_bares()}
    return render(request, "bares/listado.html", contexto)

def acerca(request):
    return HttpResponse(
        "<p>Esta guía la escribo yo para la actividad 1."
        "Está hecha con Python y Django, y los datos de los bares son de mentira.</p>"
    )

def inspector(request):
    return HttpResponse(
        f"method: {request.method}\n"
        f"path:   {request.path}\n"
        f"GET:    {dict(request.GET)}\n"
        f"navegador: {request.headers.get('User-Agent', 'desconocido')}\n"
        f"IP: {request.META.get('REMOTE_ADDR', 'desconocida')}\n"
        f"Host: {request.headers.get('Host', 'desconocido')}\n",
        content_type="text/plain; charset=utf-8",
    )


def buscar(request):
    valores = request.GET.getlist("q")
    termino = valores[0].strip().casefold() if valores else ""

    if termino == "":
        return HttpResponse(
            "Escribe un término de búsqueda: /bares/buscar/?q=camarones"
        )

    aviso = ""
    if len(valores) > 1:
        aviso = "<p>El parámetro q llegó repetido; solo se atiende al primero.</p>"

    return HttpResponse(
        f"{aviso}<p>Buscando «{escape(termino)}»...</p>"
    )

# def buscar(request):
#     termino = request.GET.get("q", "").strip()
#     if termino == "":
#         return HttpResponse(
#             "Escribe un término de búsqueda: /bares/buscar/?q=camarones"
#         )
#     return HttpResponse(f"Buscando «{escape(termino)}»...")


def detalle(request, pk):
    bar = datos.obtener_bar(pk)
    if bar is None:
        return HttpResponseNotFound(
            "No hay ningún bar con ese identificador."
        )
    return render(request, "bares/detalle.html", {"bar": bar})


def plato(request, pk):
    return HttpResponse(f"El plato estrella del bar {pk}")
