from django.shortcuts import render
from .models import ContactMessage, Product
from django.core.mail import send_mail
from datetime import datetime

def home(req):
    return render(req, "home.html")

def about(req):
    return render(req, "about.html")

def products(req):
    if req.method == "POST":
        name = req.POST.get("name")
        desc = req.POST.get("desc")
        price = req.POST.get("price")

        Product.objects.create(name=name, desc=desc, price=price)

    all_products = Product.objects.all()
    return render(req, "products.html", {"products": all_products})

def contact(req):
    email_data = None

    if req.method == "POST":
        name = req.POST.get("name")
        email = req.POST.get("email")
        message = req.POST.get("message")

        subject = f"Message from {name}"
        to_email = "your_email@gmail.com"

        send_mail(
            subject=subject,
            message=message,
            from_email=email,
            recipient_list=[to_email],
        )

        ContactMessage.objects.create(name=name, email=email, message=message)

        email_data = {
            "subject": subject,
            "from_email": email,
            "to_email": to_email,
            "message": message,
            "date": datetime.now(),
        }

    return render(req, "contact.html", {"email_data": email_data})
