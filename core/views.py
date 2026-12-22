from django.shortcuts import render, get_object_or_404, redirect
from .models import Service, Subscribe

def home_page(request):
    return render(request, 'home.html')

def suscribe_success_page(request):
    return render(request, 'suscribe_success.html')

def services_list_page(request):
    services = Service.objects.filter(is_active=True)
    return render(request, 'services.html', context={'services': services})


def service_detail(request, id):
    serv_id = Service.objects.filter(is_active=True)
    service = get_object_or_404(serv_id, id=id)

    return render(request, 'service.html', context={
        'service': service,
        'id': id
    })


def suscribe(request, service_id):
    service = get_object_or_404(Service, id=service_id, is_active=True)

    if request.method == 'POST':
        full_name = request.POST.get('full_name')
        phone_number = request.POST.get('phone_number')

        if full_name and phone_number:
            Subscribe.objects.create(
                service=service,
                full_name=full_name,
                phone_number=phone_number
            )
            return redirect('suscribe_success')

    return render(request, "suscribe.html", {'service': service})
    
