from django.shortcuts import render
from .models import *

def index(request):
    clients = Customers.objects.all()
    orders = Orders.objects.all()
    return render(request, "index.html", {"clients": clients,
                                          "orders": orders})

# изменение данных в бд
def edit(request, id):
    try:
        client = Customers.objects.get(id=id)

        if request.method == "POST":
            client.surname = request.POST.get("Фамилия")
            client.phone = request.POST.get("Теленон")
            client.adress = request.POST.get("Адрес")
            client.save()
            return HttpResponseRedirect("/")
        else:
            return render(request, "edit.html", {"client": client})
    except Customers.DoesNotExist:
        return HttpResponseNotFound("<h2>Customer not found</h2>")

# удаление данных из бд
def delete(request, id):
    try:
        client = Customers.objects.get(id=id)
        client.delete()
        return HttpResponseRedirect("/")
    except Customers.DoesNotExist:
        return HttpResponseNotFound("<h2>Product not found</h2>")