from django.shortcuts import render, redirect
from .forms import ClienteForm
 



# Create your views here.

def home(request):
    return render(request, 'forms.html', { 'form': ClienteForm()})  #rederiza o forms no template forms.html

def adicionar_cliente(request):
    if request.method == 'POST':
        form = ClienteForm(request.POST)
        if form.is_valid(): #Verifica se o formulário é válido
            form.save() #Salva o formulário na base de dados
            return redirect('home')  #Redireciona para a página inicial
    else:
        form = ClienteForm()
    return render(request, 'forms.html', {'form': form})