from django.shortcuts import render, redirect, get_object_or_404
from .models import Articulo
from .forms import ArticuloForm
# Create your views here.

def lista_articulos(request):
    articulos = Articulo.objects.all()
    return render(request, 'articulos/lista.html', {'articulos' : articulos})

def crear_articulo(request):
    if request.method == "POST":
        form = ArticuloForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lista_articulos')
    else:
        form = ArticuloForm()
    return render(request, 'articulos/form.html', {'form' : form})

def editar_articulo(request, id):
    articulo = get_object_or_404(Articulo, id=id)
    if request.method == "POST":
        form = ArticuloForm(request.POST, instance=articulo)
        if form.is_valid():
            form.save()
            return redirect('lista_articulos')
    else:
        form = ArticuloForm(instance=articulo)
    return render(request, 'articulos/form.html', {'form' : form})

def eliminar_articulo(request, id):
    curso = get_object_or_404(Articulo, id=id)
    curso.delete()
    return redirect('lista_articulos')

