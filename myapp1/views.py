from django.shortcuts import render,HttpResponse,redirect

from .models import reg,emp
from .forms import stu_form
from django.http import JsonResponse
from .models import Student

from django.contrib import messages

import os
from google import genai
from django.http import JsonResponse


import os
import mimetypes

from pathlib import Path
from django.conf import settings
from django.http import JsonResponse
from google import genai
from google.genai import types

import os
from django.shortcuts import render
from django.http import HttpResponse
from google import genai
from google.genai import types

# Create your views here.
def home(request):
    return render(request,"home.html")

def about(request):
    return render(request,"about.html")

def register(request):
    return render(request,"reg.html")


def formsave(request):
    if request.method=="POST":
        fn=request.POST["fullname"]
        em=request.POST["email"]
        ps=request.POST["password"]
        cn=request.POST["contact"]
        ct=request.POST["city"]

        r=reg(fullname=fn,email=em,password=ps,contact=cn,city=ct)
        r.save()
        messages.success(request,"Registered Successfully")
        return redirect("/viewdata")
    else:
        messages.warning(request,"Registration Failed")
        return redirect("/register")
        
    
def viewdata(request):
    data=reg.objects.all().order_by('-id')
    return render(request,"viewdata.html",{'data':data})

def delete(request,id):
    reg.objects.filter(id=id).delete()

    return redirect("/viewdata")

def edit(request):
    id=request.GET["id"]

    data = reg.objects.filter(id=id)

    return render(request, 'edit.html', {'data': data})


def form_update(request):
    if request.method=="POST":
        id=request.POST["id"]
        fn=request.POST["fullname"]
        em=request.POST["email"]
        ps=request.POST["password"]
        cn=request.POST["contact"]
        ct=request.POST["city"]

        reg.objects.filter(id=id).update(fullname=fn,email=em,password=ps,contact=cn,city=ct)
        
        messages.success(request,"Updated Successfully")
        return ("/veiwdata")
    else:
        messages.warning(request,"Updataion Failed")
        return redirect("")


def loginpage(request):
    return render(request, 'login.html')



def logincheck(request):
    if request.method == "POST":
        email = request.POST.get('email')
        password = request.POST.get('password')

        user = reg.objects.filter(email=email, password=password)

        if user:
            request.session['username']=email
            return redirect("/dashboard")

        else:
            messages.success(request,"Login Successfully")
            return redirect("/dashboard")
    else:

        return HttpResponse("Error")


def dashboard(request):
    if request.session.get("username") is not None:

        email=request.session.get("username")

        user=reg.objects.filter(email=email)

        return render(request,"dashboard.html",{'user':user})
    else:
        return redirect ("/login")


def logout(request):
    del request.session['username']
    return redirect("/login")


def add_cookie(request):
    msg=HttpResponse("Cokkie Set")
    msg.set_cookie("shirt","Red")
    return msg


def view_cookie(request):
    s=request.COOKIES["shirt"]
    return HttpResponse("The color of shirt is "+s)


def file_upload(request):
    return render(request, "fileupload.html")


def file_save(request):

    if request.method == "POST":

        em = request.POST.get("email")
        ph = request.FILES.get("photo")

        if not ph:
            return render(request, "fileupload.html", {
                "error": "Please select an image."
            })

        # Check image format
        if not ph.content_type.startswith("image/"):
            return render(request, "fileupload.html", {
                "error": "Please upload a valid image."
            })

        try:

            # Read uploaded image
            image_bytes = ph.read()
            mime_type = ph.content_type

            ph.seek(0)

            # Save image in database
            e = emp(email=em, photo=ph)
            e.save()

            # Gemini AI Client
            client = genai.Client(
                api_key=os.getenv("GEMINI_API_KEY")
            )

            # Image Analysis
            response = client.models.generate_content(

                model="gemini-3.5-flash-lite",

                contents=[
                    "Describe this uploaded image in simple English. "
                    "Explain the objects, people, surroundings and "
                    "important details visible in the image.",

                    types.Part.from_bytes(
                        data=image_bytes,
                        mime_type=mime_type
                    )
                ]
            )

            # Display image and information
            return render(request, "fileupload.html", {

                "uploaded_image": e.photo.url,

                "description": response.text,

                "email": em

            })

        except Exception as error:

            print("Gemini Error:", error)

            return render(request, "fileupload.html", {
                "error": "Image uploaded, but AI analysis failed. Please try again."
            })

    return HttpResponse("Invalid Request")


def form(request):
    s = stu_form()
    return render(request, "form.html", {'s': s})

def chart(request):
    return render(request, 'chart.html')


def chart_data(request):

    students = reg.objects.all()

    city_count = {}

    for s in students:
        city = s.city

        if city in city_count:
            city_count[city] += 1
        else:
            city_count[city] = 1

    names = []
    emails = []
    contacts = []
    cities = []

    for s in students:
        names.append(s.fullname)
        emails.append(s.email)
        contacts.append(s.contact)
        cities.append(s.city)

    return JsonResponse({
        'labels': list(city_count.keys()),
        'values': list(city_count.values()),
        'names': names,
        'emails': emails,
        'contacts': contacts,
        'cities': cities
    })



def test_gemini(request):

    client = genai.Client(
        api_key=os.getenv("GEMINI_API_KEY")
    )

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents="Explain Artificial Intelligence in two sentences."
    )

    return JsonResponse({
        "response": response.text
    })



def image_analysis(request):

    if request.method == "GET":

        image_name = os.path.basename(request.GET.get("image", ""))

        image_path = Path(settings.BASE_DIR) / "static" / "images" / image_name

        if not image_path.is_file():
            return JsonResponse({
                "error": "Image not found"
            }, status=404)

        mime_type, _ = mimetypes.guess_type(str(image_path))

        if not mime_type or not mime_type.startswith("image/"):
            return JsonResponse({
                "error": "Invalid image format"
            }, status=400)

        with open(image_path, "rb") as image_file:
            image_bytes = image_file.read()

        client = genai.Client(
            api_key=os.getenv("GEMINI_API_KEY")
        )

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=[
                "Describe this image in simple English. Explain what is visible in the image.",
                types.Part.from_bytes(
                    data=image_bytes,
                    mime_type=mime_type
                )
            ]
        )

        return JsonResponse({
            "description": response.text
        })