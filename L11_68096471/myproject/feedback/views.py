from django.shortcuts import render, redirect
from .models import Person

def home(request):

    if request.method == "POST":
        name = request.POST.get('name')
        age = request.POST.get('age')

        Person.objects.create(
            name=name,
            age=age
        )

        return redirect('/')

    all_person = Person.objects.all()

    return render(request,'index.html',{
        'all_person': all_person
    })

def delete_person(request, person_id):
    person = Person.objects.get(id=person_id)
    person.delete()
    return redirect('/')

def edit_person(request, person_id):
    person = Person.objects.get(id=person_id)

    if request.method == "POST":
        person.name = request.POST.get('name')
        person.age = request.POST.get('age')
        person.save()
        return redirect('/')

    return render(request, 'edit.html', {'person': person})