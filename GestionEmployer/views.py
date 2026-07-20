from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import ListView
from .models import Employer
from django.views.generic import CreateView, UpdateView, DeleteView
from .forms import EmployerForms

class EmployerListe(ListView):
    model =Employer
    template_name="index.html"
    context_object_name="employes"
#ajouter
class EmployerAjout(CreateView):
    model=Employer
    form_class=EmployerForms
    template_name="ajout.html"
    success_url=reverse_lazy("liste")

#modifier
class EmployerModifier(UpdateView):
    model=Employer
    form_class=EmployerForms
    template_name="modifier.html"
    success_url=reverse_lazy("liste")

#suprimer
class EmployerSuprimer(DeleteView):
    model=Employer
    form_name=EmployerForms
    template_name="index.html"
    success_url=reverse_lazy("liste")

    