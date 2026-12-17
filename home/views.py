import re
from urllib.parse import quote
from django import forms
from django.conf import settings
from django.shortcuts import render, redirect


class ContactForm(forms.Form):
    name = forms.CharField(max_length=80)
    message = forms.CharField(max_length=1000, widget=forms.Textarea(attrs={"rows": 4}))


projects = [
    ("Neural Style Transfer", "Computer vision", "TensorFlow · Flask · VGG19",
     "Turn a photograph into artwork by borrowing the colours and textures of a second image.",
     "The web interface handles uploads and previews. VGG19 extracts features from both images. Gradient descent adjusts the output pixels to preserve the photograph’s structure while matching the artwork’s texture."),
    ("Speed Runner", "Machine learning", "Python · Pandas · Scikit-learn",
     "Classify running pace as slow, normal or fast from motion data.",
     "The pipeline prepares motion features with Pandas and feeds them into a supervised classifier. A web interface presents the predicted pace in plain language."),
    ("Responsive Blog", "Web development", "HTML · CSS · JavaScript",
     "Browse food, technology and news stories on a phone or desktop.",
     "A collapsible sidebar keeps categories accessible on narrow screens. JavaScript filters articles by topic and search terms, and a comment section supports reader feedback."),
]


def index(request):
    form = ContactForm(request.POST if request.method == "POST" else None)
    number = settings.WHATSAPP_NUMBER
    ready = bool(re.fullmatch(r"[1-9][0-9]{6,14}", number))
    if ready and request.method == "POST" and form.is_valid():
        data = form.cleaned_data
        text = f"Hi Krishna, this is {data['name']}. I found your portfolio.\n\n{data['message']}"
        return redirect(f"https://wa.me/{number}?text={quote(text, safe='')}")
    return render(request, "index.html", {
        "projects": projects, "form": form, "ready": ready, "local": settings.DEBUG
    })
