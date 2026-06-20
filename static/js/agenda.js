$(function () {
    "use strict";

    /* ---------------------------------------------------------------
     * Recordar la pestaña activa (Contacto / Dirección / Teléfonos)
     * para que, si el formulario se vuelve a mostrar por errores de
     * validación, el usuario siga viendo la misma pestaña.
     * ------------------------------------------------------------- */
    $('#contactoTabs a[data-toggle="tab"]').on("shown.bs.tab", function (e) {
        var tabId = $(e.target).attr("href").replace("#panel-", "");
        $("#id_active_tab").val(tabId);
    });

    /* ---------------------------------------------------------------
     * Formset dinámico de teléfonos (django formset)
     * ------------------------------------------------------------- */
    var $container = $("#telefonos-container");
    var $template = $("#template-telefono-vacio");
    var $btnAgregar = $("#btn-agregar-telefono");
    var $totalForms = $("#id_telefonos-TOTAL_FORMS");

    function reindexarTelefonos() {
        var $filas = $container.find("[data-telefono-row]");

        $filas.each(function (index) {
            var $fila = $(this);

            $fila.find("[name]").each(function () {
                var nombre = $(this).attr("name").replace(
                    /telefonos-(\d+|__prefix__)-/, "telefonos-" + index + "-"
                );
                $(this).attr("name", nombre);
            });

            $fila.find("[id]").each(function () {
                var id = $(this).attr("id").replace(
                    /telefonos-(\d+|__prefix__)-/, "telefonos-" + index + "-"
                );
                $(this).attr("id", id);
            });

            $fila.find("label[for]").each(function () {
                var forAttr = $(this).attr("for").replace(
                    /telefonos-(\d+|__prefix__)-/, "telefonos-" + index + "-"
                );
                $(this).attr("for", forAttr);
            });
        });

        $totalForms.val($filas.length);
    }

    function activarBotonCancelar($fila) {
        $fila.find(".btn-cancelar-telefono").on("click", function () {
            $fila.remove();
            reindexarTelefonos();
        });
    }

    function activarBotonEliminar($fila) {
        $fila.find(".btn-eliminar-telefono").on("click", function () {
            $fila.find('input[type="checkbox"][name$="-DELETE"]').prop("checked", true);
            $fila.addClass("d-none");
        });
    }

    // Filas que ya existían al cargar la página (teléfonos guardados).
    $container.find("[data-telefono-row]").each(function () {
        var $fila = $(this);
        activarBotonCancelar($fila);
        activarBotonEliminar($fila);
    });

    // Agregar una nueva fila (clonada de la plantilla con prefijo __prefix__).
    $btnAgregar.on("click", function () {
        var html = $template.html();
        var $nuevaFila = $(html.trim());

        $container.append($nuevaFila);
        reindexarTelefonos();
        activarBotonCancelar($nuevaFila);
        activarBotonEliminar($nuevaFila);
    });
});
