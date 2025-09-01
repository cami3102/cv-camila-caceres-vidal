from fpdf import FPDF

class HarvardCV(FPDF):
    def header(self):
        self.set_font('Times', 'B', 14)
        self.cell(0, 10, 'Camila Cáceres Vidal', ln=True)
        self.set_font('Times', '', 11)
        self.cell(0, 8, 'Puente Alto, Región Metropolitana | +56 9 3894 0437 | caceresvidalcamila@gmail.com', ln=True)
        self.cell(0, 8, 'LinkedIn: linkedin.com/in/camila-caceres-vidal-ba86a526a | GitHub: github.com/cami3102', ln=True)
        self.ln(5)

    def chapter_title(self, title):
        self.set_font('Times', 'B', 12)
        self.set_fill_color(230, 230, 230)
        self.cell(0, 8, title, ln=True, fill=True)
        self.ln(1)

    def chapter_body(self, text):
        self.set_font('Times', '', 11)
        self.multi_cell(0, 7, text)
        self.ln()

pdf = HarvardCV()
pdf.add_page()

pdf.chapter_title("Resumen Profesional")
pdf.chapter_body("""Desarrolladora Full-Stack Junior, egresada del Bootcamp Full-Stack Java Developer en Generation Chile y actualmente cursando la carrera de Analista Programador en DuocUC. Apasionada por crear soluciones tecnológicas eficientes y escalables utilizando Java, Python, HTML, CSS y SQL. Poseo habilidades en trabajo colaborativo, comunicación efectiva, resolución de problemas y una fuerte orientación al aprendizaje continuo.""")

pdf.chapter_title("Formación Académica")
pdf.chapter_body("""Bootcamp Full-Stack Java Developer, Generation Chile (Mayo - Septiembre 2025)
Programa finalizado. Formación intensiva en desarrollo full-stack con enfoque en Java, desarrollo ágil, buenas prácticas, y trabajo colaborativo.

Analista Programador, DuocUC - Sede Puente Alto (2024 - Actualidad)
Formación técnica en lógica de programación, estructuras de datos, bases de datos y desarrollo de software.

Enseñanza Media Cientifico-Humanista, Colegio de Adultos Manquehue - Santiago (2021)
""")

pdf.chapter_title("Habilidades Técnicas")
pdf.chapter_body("""Lenguajes: Java, Python, SQL, HTML, CSS
Desarrollo: Full-Stack, Front-end, Back-end
Herramientas: Git, GitHub, herramientas administrativas internas
""")

pdf.chapter_title("Habilidades Blandas")
pdf.chapter_body("""Trabajo en equipo
Comunicación efectiva
Adaptabilidad
Resolución de problemas
Responsabilidad
Aprendizaje continuo
""")

pdf.chapter_title("Experiencia Laboral")
pdf.chapter_body("""Operaria Multifuncional, Mercado Libre - Quilicura, RM (Mayo 2023 - Abril 2024)
Coordinación de despacho, packing y picking. Uso de aplicaciones internas para administración de productos y pedidos.

Operaria Multifuncional / Ayudante de Supervisión, SILS - Bodegas San Francisco, Pudahuel, RM (Febrero 2022 - Julio 2022)
Apoyo en supervisión logística y conteo de stock. Documentación de procesos operativos mediante herramientas administrativas.
""")

pdf.chapter_title("Proyectos Relevantes")
pdf.chapter_body("""Gestor de Tareas (CRUD) - Java + SQL
Aplicación de consola para administrar tareas: crear, listar, editar y eliminar.

Sitio Web Personal - HTML + CSS
Página responsive con enlaces a LinkedIn y GitHub como portafolio básico.
""")

pdf.output("CV_Camila_Caceres_Vidal.pdf")
