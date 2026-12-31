from django.shortcuts import render
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required

# Create your views here.


from django.http import JsonResponse
from django.db import connection

def db_test(request):
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT 1")
            result = cursor.fetchone()

        return JsonResponse({
            "database": "working",
            "result": result
        })

    except Exception as e:
        return JsonResponse({
            "database": "failed",
            "error": str(e)
        })



def home(request):
    return render(request, ('home.html'), {})

def about(request):
    return render(request, ('about.html'), {})

@login_required
def sales(request):
    return render(request, ('sales.html'), {})
