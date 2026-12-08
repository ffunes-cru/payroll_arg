"""@file
La guía de usuario funciona tal como está escrita: cada paso se hace con `Form`, que reproduce lo que hace
la interfaz (onchanges, campos visibles y de sólo lectura) en lugar de escribir directo en los modelos."""
import base64

from odoo.exceptions import UserError
from odoo.tests import Form, TransactionCase, tagged


@tagged("post_install", "-at_install")
class TestGuiaUsuario(TransactionCase):
    """Sigue la guía de uso (docs/usuario/) con dos empleados cargados como dice
    docs/usuario/empleados-alta.md: uno con fecha de inicio de contrato y otro sin ella."""

    @classmethod
    def setUpClass(cls):
        """Compañía con CUIT y los dos empleados dados de alta por formulario."""
        super().setUpClass()
        cls.env.company.cuit = "30712345679"
        cls.con_contrato = cls._alta("Guía Con Contrato", "20301112220", 7001, "2024-01-01")
        cls.sin_contrato = cls._alta("Guía Sin Contrato", "20402223333", 7002, False)

    @classmethod
    def _alta(cls, nombre, cuil, legajo, inicio):
        """Alta de un empleado como indica la guía, en la pestaña Nómina del formulario.

        @param nombre Nombre.
        @param cuil CUIL.
        @param legajo Legajo.
        @param inicio Fecha de inicio del contrato, o False para no cargarla.
        @return hr.employee.
        """
        form = Form(cls.env["hr.employee"])
        form.name = nombre
        form.cuil = cuil
        form.legajo = legajo
        form.cbu = "0110000330000000000000"
        if inicio:
            form.contract_date_start = inicio
        form.labor_category_id = cls.env.ref("payroll_arg.afip_cat_uom_operario")
        form.cct_id = cls.env.ref("payroll_arg.afip_cct_uom")
        return form.save()

    def _lote(self, tipo, desde, hasta):
        """Lote creado por formulario. El período se elige con el selector de rango, que `Form` no
        maneja: las fechas entran por contexto.

        @param tipo Tipo de liquidación.
        @param desde Inicio.
        @param hasta Fin.
        @return hr.payslip.run.
        """
        form = Form(self.env["hr.payslip.run"].with_context(default_date_start=desde, default_date_end=hasta))
        form.name = f"Guía {tipo}"
        form.tipo_liquidacion = tipo
        return form.save()

    def _generar(self, lote, empleados):
        """Botón Generar Recibos del lote.

        @param lote hr.payslip.run.
        @param empleados Empleados elegidos.
        """
        form = Form(self.env["hr.payslip.employees"].with_context(active_id=lote.id, active_model="hr.payslip.run"))
        for empleado in empleados:
            form.employee_ids.add(empleado)
        form.save().compute_sheet()

    # ── G1: recibo nuevo desde el formulario ──

    def test_g1_recibo_nuevo_por_formulario(self):
        """Un recibo nuevo desde Liquidaciones del empleado abre y calcula: el formulario elige el
        empleado antes que el contrato, y la antigüedad no puede romperse sin contrato."""
        for empleado in (self.sin_contrato, self.con_contrato):
            form = Form(self.env["hr.payslip"])
            form.employee_id = empleado
            form.date_from = "2026-08-01"
            form.date_to = "2026-08-15"
            recibo = form.save()
        self.assertEqual(recibo.contract_id, self.con_contrato.version_id)
        self.assertEqual(recibo.struct_id, self.env.ref("payroll_arg.structure_jornal_quincenal_arg"))
        self.assertEqual(recibo.antiguedad_anios, 2)
        recibo.compute_sheet()
        self.assertTrue(recibo.line_ids)

    # ── G4: empleado sin contrato en un lote ──

    def test_g4_lote_con_empleado_sin_contrato(self):
        """Generar un lote con un empleado sin contrato avisa quién es y dónde se corrige, antes de crear
        recibos; el lote no queda a medias."""
        lote = self._lote("1° Quincena", "2026-08-01", "2026-08-15")
        with self.assertRaises(UserError) as error:
            self._generar(lote, self.con_contrato | self.sin_contrato)
        self.assertIn("Guía Sin Contrato", str(error.exception))
        self.assertIn("Fecha de inicio del contrato", str(error.exception))
        self.assertFalse(lote.slip_ids)

    # ── G3: plantilla de alta masiva ──

    def test_g3_plantilla_de_empleados_se_importa(self):
        """La plantilla de alta masiva (docs/usuario/empleados-importar.md) se puede importar tal cual: sus
        CUIL de ejemplo son válidos."""
        exportar = self.env["payroll.arg.employee.wizard"].create({"operation_mode": "export", "export_type": "template"})
        exportar.action_export_excel()
        importar = self.env["payroll.arg.employee.wizard"].create({
            "operation_mode": "import", "data_file": exportar.export_file, "filename": "plantilla.xlsx"})
        importar.action_import_file()
        self.assertIn("Empleados Creados: 2", importar.result_summary)
        self.assertNotIn("Errores", importar.result_summary)

    def test_t12_importar_no_toca_empleado_de_otra_compania(self):
        """Con acceso a dos compañías, una fila con el legajo y el CUIL de un empleado de la otra da de
        alta uno nuevo en la compañía activa y no modifica al de la otra (RR. HH. repite legajos entre
        compañías y la misma persona puede estar en dos)."""
        otra = self.env["res.company"].create({"name": "Otra compañía del grupo"})
        ajeno = self.env["hr.employee"].create({
            "name": "Empleado de la otra", "company_id": otra.id, "legajo": 7100, "cuil": "20301234563"})
        env = self.env(context=dict(self.env.context, allowed_company_ids=[self.env.company.id, otra.id]))
        importar = env["payroll.arg.employee.wizard"].create({
            "operation_mode": "import", "filename": "alta.csv",
            "data_file": base64.b64encode(b"legajo,nombre,cuil\n7100,Alta en la activa,20301234563\n")})
        importar.action_import_file()
        self.assertIn("Empleados Creados: 1", importar.result_summary)
        self.assertEqual(ajeno.name, "Empleado de la otra")
        nuevo = env["hr.employee"].search([("legajo", "=", 7100), ("company_id", "=", self.env.company.id)])
        self.assertEqual(nuevo.name, "Alta en la activa")

    # ── T1: recargar el F.572 sin declaraciones ──

    def test_t1_recargar_siradig_sin_f572(self):
        """*Recargar desde Último F.572* sin declaraciones muestra el aviso, no un error de Python."""
        with self.assertRaises(UserError):
            self.con_contrato.action_reapply_latest_siradig()

    # ── F1: una sola pestaña Nómina ──

    def test_f1_una_sola_pestana_nomina(self):
        """El formulario del empleado tiene una sola pestaña de nómina, la estándar, con los datos
        argentinos y sin los campos que no se usan."""
        from lxml import etree
        arch = etree.fromstring(self.env["hr.employee"].get_view(self.env.ref("hr.view_employee_form").id)["arch"])
        self.assertFalse(arch.xpath("//page[@string='Nómina Argentina']"))
        pagina = arch.xpath("//page[@name='payroll_information']")[0]
        campos = [campo.get("name") for campo in pagina.iter("field")]
        for campo in ("contract_date_start", "wage_type", "wage", "struct_id", "resource_calendar_id", "cuil",
                      "legajo", "cct_id", "labor_category_id", "afip_situation_id", "afip_contract_type_id",
                      "aporte_adicional_ss_monto", "ganancias_hijos"):
            self.assertIn(campo, campos, campo)
        for campo in ("wage", "struct_id", "resource_calendar_id"):
            self.assertEqual(campos.count(campo), 1, campo)
        for campo in ("contract_type_id", "structure_type_id"):
            nodo = pagina.xpath(f".//field[@name='{campo}']")
            self.assertTrue(not nodo or nodo[0].get("invisible") in ("1", "True"), campo)

    # ── Recorrido: la guía completa ──

    def test_recorrido_quincena_completa(self):
        """Quincena, novedades, revisión, exportación y cierre (docs/usuario/quincena.md y siguientes): lote,
        valores del lote, matriz, recibo, exportaciones y cierre."""
        lote = self._lote("1° Quincena", "2026-08-01", "2026-08-15")
        self._generar(lote, self.con_contrato)
        recibo = lote.slip_ids
        self.assertEqual(len(recibo), 1)
        form = Form(lote)
        with form.novelty_ids.new() as valor:
            valor.input_id = self.env["hr.rule.input"].search([("code", "=", "PRECIO_VIANDA")], limit=1)
            valor.amount = 2500
        form.save()
        lote.novelty_ids.action_apply()
        viandas = recibo.input_line_ids.filtered(lambda i: i.code == "CANT_VIANDAS")
        form = Form(lote)
        fila = lote.input_qty_line_ids.ids.index(viandas.id)
        with form.input_qty_line_ids.edit(fila) as celda:
            celda.amount = 10
        form.save()
        form = Form(recibo)
        form.prev_month_gross_manual = 900000
        form.save()
        lote.action_compute_payslips()
        lineas = {linea.code: linea.total for linea in recibo.line_ids}
        self.assertEqual(lineas["DESC_VIANDAS"], -25000)
        self.assertEqual(lineas["BASIC_HORAS"], 88 * 4500)
        for tipo in ("recibo_pdf", "lsd_txt", "f931_txt", "banco_galicia", "banco_santander"):
            exportar = self.env["payroll.arg.export.wizard"].create({"payslip_run_id": lote.id, "report_type": tipo})
            exportar.action_generate_report()
            self.assertTrue(exportar.file_data, tipo)
        lote.close_payslip_run()
        self.assertEqual(recibo.state, "done")

    def test_recorrido_otras_liquidaciones(self):
        """Liquidaciones especiales (docs/usuario/): vacaciones aprobadas por formulario y lotes de
        Vacaciones, SAC, Liquidación Final, Mensual y Ajustes."""
        form = Form(self.env["hr.leave"])
        form.employee_id = self.con_contrato
        form.holiday_status_id = self.env.ref("payroll_arg.holiday_status_vacaciones_lct")
        form.request_date_from = "2026-09-07"
        form.request_date_to = "2026-09-20"
        licencia = form.save()
        licencia.action_approve()
        if licencia.state != "validate":
            licencia.action_validate()
        for tipo, desde, hasta in (("Vacaciones", "2026-09-07", "2026-09-20"), ("SAC", "2026-07-01", "2026-12-31"),
                                   ("Liquidación Final", "2026-09-01", "2026-09-15"),
                                   ("Ajustes", "2026-09-01", "2026-09-30")):
            lote = self._lote(tipo, desde, hasta)
            self._generar(lote, self.con_contrato)
            lote.action_compute_payslips()
            self.assertTrue(lote.slip_ids.line_ids, tipo)
        vacaciones = self.env["hr.payslip.run"].search([("name", "=", "Guía Vacaciones")]).slip_ids
        self.assertEqual(vacaciones.input_line_ids.filtered(lambda i: i.code == "VAC_DIAS").amount, 14)
