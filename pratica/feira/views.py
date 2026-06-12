from django.shortcuts import render

# Create your views here.

from django.http import HttpResponse


def sobre_nos(request):
    contexto = {
        'NomeLoja': 'AngelaStores',
        'AnoFundacao': 2015,
        'Servicos': [
            'Frete Grátis',
            'Entrega Rápida',
            'Suporte 12 horas',
        ],
        }
    return render(request, 'feira/sobre.html', contexto)

def produtos(request):
    contexto = {
        'titulo': 'Lista de Produtos',
        'nome_loja': 'AngelaStores',
        'produtos': [
            {'Nome': 'Camisa Lupo', 'Preco': 20.00},
            {'Nome': 'Calça Jeans', 'Preco': 250.00},
            {'Nome': 'Sandalia Nago', 'Preco': 458.00},
            {'Nome': 'Bolça Foliada', 'Preco': 2850.00},
            {'Nome': 'Vestido Liga', 'Preco': 30.00},
        ],
    }

    return render(request, 'feira/produtos.html', contexto)
