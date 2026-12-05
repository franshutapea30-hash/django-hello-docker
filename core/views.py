from django.http import HttpResponse

def hello_world(request):
    return HttpResponse("Hello, World! Django berjalan di dalam Docker.")
