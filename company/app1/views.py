from django.shortcuts import render
from django.views.generic import ListView,TemplateView,DetailView,CreateView,UpdateView,DeleteView
from .models import company
from django.urls import reverse_lazy


class companyview(ListView):
    model=company
    template_name="app1/all.html"
    context_object_name='companies'

class companyview1(ListView):
    model=company
    template_name="app1/first.html"
    context_object_name='companies'

class detailview(DetailView):
    model=company
    template_name="app1/detail.html"
    context_object_name='companies'

class companyinsert(CreateView):
    model=company
    fields=['Name','CEO','Location']    

class companyupdate(UpdateView):
    model=company
    fields= ['Name','CEO','Location']
    success_url=reverse_lazy("companyname")

class companydelete(DeleteView):
    model=company
    success_url=reverse_lazy("companyname")
