from django.shortcuts import render, redirect, get_object_or_404
from .models import Livro
from .form import LivroForm

LIVROS = [
    {"titulo": "Python Básico", "autor": "João Silva", "preco": 50.0},
    {"titulo": "Java Básico", "autor": "Paulo Silva", "preco": 58.0},
    {"titulo": "JavaScript Básico", "autor": "José Silva", "preco": 55.0},
    {"titulo": "Banco de Dados", "autor": "André Silva", "preco": 57.0},
    {"titulo": "HTML", "autor": "André Silva", "preco": 55.0},
    {"titulo": "Django Básico", "autor": "André Silva", "preco": 57.0}
]

def lista_livros(request):
    return  render(request, "lista.html", {"livros" : LIVROS})

def listar_livros(request):
    livros = Livro.objects.all()
    return render(request, 'listar_ORM.html', {'livros': livros})

def adicionar_livro(request):
    if request.method == "POST":
        titulo = request.POST.get("titulo")
        autor = request.POST.get("autor")
        preco = request.POST.get("preco")

        # Validação simples
        if titulo and autor and preco:
            try:
                preco = float(preco)
                LIVROS.append({"titulo": titulo, "autor": autor, "preco": preco})
            except ValueError:
                pass  # Ignora se o preço não for um número

        return redirect("listar_livros")

    return render(request, "form_atualiza.html")

def novo_livro(request):
    if request.method == 'POST':
        form = LivroForm(request.POST)
        if form.is_valid():
            form.save()  # ORM: INSERT no banco
            return redirect('listar_livros')
    else:
        form = LivroForm()
    return render(request, 'form_novo_ORM.html', {'form': form, 'titulo': 'Novo Livro'})

def editar_livro(request, id):
    livro = get_object_or_404(Livro, id=id)
    if request.method == 'POST':
        form = LivroForm(request.POST, instance=livro)
        if form.is_valid():
            form.save()  # ORM: UPDATE no banco
            return redirect('listar_livros')
    else:
        form = LivroForm(instance=livro)
    return render(request, 'form_novo_ORM.html', {'form': form, 'titulo': 'Editar Livro'})

def excluir_livro(request, id):
    livro = get_object_or_404(Livro, id=id)
    if request.method == 'POST':
        livro.delete()  # ORM: DELETE no banco
        return redirect('listar_livros')
    return render(request, 'confirmar_exclusao.html', {'livro': livro})