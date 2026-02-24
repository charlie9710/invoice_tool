from flask import Flask, render_template, request, send_file
from xhtml2pdf import pisa
import io

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        html = render_template("invoice.html", data=request.form)
        
        # Crear PDF en memoria
        pdf_buffer = io.BytesIO()
        pisa.CreatePDF(html, dest=pdf_buffer)
        pdf_buffer.seek(0)
        
        return send_file(pdf_buffer, 
                        as_attachment=True, 
                        download_name="factura.pdf",
                        mimetype='application/pdf')
    return render_template("form.html")

if __name__ == "__main__":
    app.run(debug=True)