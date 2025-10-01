from django.shortcuts import render, redirect

LIVROS = [
    {"titulo": "Python Básico", "autor": "João Silva", "preco": 50.0},
    {"titulo": "Java Básico", "autor": "Paulo Silva", "preco": 58.0},
    {"titulo": "JavaScript Básico", "autor": "José Silva", "preco": 55.0},
    {"titulo": "Banco de Dados", "autor": "André Silva", "preco": 57.0},
    {"titulo": "HTML", "autor": "André Silva", "preco": 55.0},
    {"titulo": "Django Básico", "autor": "André Silva", "preco": 57.0}
]

def listar_livros(request):
    return  render(request, "lista.html", {"livros" : LIVROS})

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
