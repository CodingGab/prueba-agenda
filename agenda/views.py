from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render

from .forms import ContactoForm, DireccionForm, TelefonoFormSet
from .models import Contacto, Direccion, Telefono


def inicio(request):
    contactos = Contacto.objects.all().order_by("nombre", "apellidos")
    return render(request, "agenda/inicio.html", {
        "contactos": contactos,
    })


def contacto_nuevo(request):
    if request.method == "POST":
        form = ContactoForm(request.POST, request.FILES)
        if form.is_valid():
            contacto = form.save()
            messages.success(
                request,
                "El contacto se creó correctamente, ahora puedes capturar "
                "su dirección y teléfonos."
            )
            return redirect("agenda:contacto_editar", pk=contacto.pk)
    else:
        form = ContactoForm()

    return render(request, "agenda/contacto_form.html", {
        "form": form,
    })


def contacto_editar(request, pk):
    contacto = get_object_or_404(Contacto, pk=pk)
    direccion, _ = Direccion.objects.get_or_create(contacto=contacto)
    telefonos_qs = Telefono.objects.filter(contacto=contacto).order_by("id")

    if request.method == "POST":
        active_tab = request.POST.get("active_tab") or "contacto"
        contacto_form = ContactoForm(request.POST, request.FILES, instance=contacto)
        direccion_form = DireccionForm(request.POST, instance=direccion)
        telefono_formset = TelefonoFormSet(
            request.POST, queryset=telefonos_qs, prefix="telefonos"
        )

        if (
            contacto_form.is_valid()
            and direccion_form.is_valid()
            and telefono_formset.is_valid()
        ):
            contacto_form.save()
            direccion_form.save()

            telefonos = telefono_formset.save(commit=False)
            for telefono in telefonos:
                telefono.contacto = contacto
                telefono.save()
            for telefono in telefono_formset.deleted_objects:
                telefono.delete()

            messages.success(request, "El contacto se actualizó correctamente.")
            return redirect("agenda:contacto_editar", pk=contacto.pk)

        messages.error(
            request, "Revisa los datos capturados, existen errores en el formulario."
        )
    else:
        active_tab = "contacto"
        contacto_form = ContactoForm(instance=contacto)
        direccion_form = DireccionForm(instance=direccion)
        telefono_formset = TelefonoFormSet(queryset=telefonos_qs, prefix="telefonos")

    return render(request, "agenda/contacto_editar.html", {
        "contacto": contacto,
        "contacto_form": contacto_form,
        "direccion_form": direccion_form,
        "telefono_formset": telefono_formset,
        "active_tab": active_tab,
    })


def contacto_eliminar(request, pk):
    contacto = get_object_or_404(Contacto, pk=pk)
    if request.method == "POST":
        contacto.delete()
        messages.success(request, "El contacto se eliminó de la agenda.")
    return redirect("agenda:inicio")
