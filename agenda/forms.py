from django import forms
from django.forms import modelformset_factory

from .models import Contacto, Direccion, Telefono


class BootstrapModelForm(forms.ModelForm):
    """
    ModelForm base que agrega automáticamente las clases de Bootstrap
    a cada uno de los widgets de los campos del formulario.
    """

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            css_class = "form-control"
            if isinstance(field.widget, forms.CheckboxInput):
                css_class = "form-check-input"
            existente = field.widget.attrs.get("class", "")
            field.widget.attrs["class"] = f"{existente} {css_class}".strip()


class ContactoForm(BootstrapModelForm):
    class Meta:
        model = Contacto
        fields = ["nombre", "apellidos", "fotografia", "fecha_nacio"]
        widgets = {
            "fecha_nacio": forms.DateInput(
                attrs={"type": "date"}, format="%Y-%m-%d"
            ),
        }


class DireccionForm(BootstrapModelForm):
    class Meta:
        model = Direccion
        fields = [
            "calle",
            "numero_exterior",
            "numero_interior",
            "colonia",
            "municipio",
            "estado",
            "referencias",
        ]
        widgets = {
            "referencias": forms.Textarea(attrs={"rows": 4}),
        }


class TelefonoForm(BootstrapModelForm):
    class Meta:
        model = Telefono
        fields = ["tipo", "alias", "numero"]


TelefonoFormSet = modelformset_factory(
    Telefono,
    form=TelefonoForm,
    extra=0,
    can_delete=True,
)
