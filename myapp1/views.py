from django.shortcuts import render,HttpResponse,redirect

from .models import reg,emp
from .forms import stu_form
from django.http import JsonResponse
from .models import Student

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
        return HttpResponse("Registered Successfully")
    else:
        return "Error"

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
        
        return redirect("/viewdata")
    else:
        return HttpResponse ("Error")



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
            return render(request,'/login')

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
    return render(request,"fileupload.html")

def file_save(request):
    if request.method=="POST":
        em=request.POST["email"]
        ph=request.FILES["photo"]

        e=emp(email=em,photo=ph)
        e.save()

        return HttpResponse("Upload Succesfully")

    else:
        return HttpResponse("Error")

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