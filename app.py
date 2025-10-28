from flask import Flask, request, render_template, jsonify, redirect, url_for
import os
import smtplib
from email.message import EmailMessage

app = Flask(__name__)
def send_email(subject: str, body: str, email_to: str) -> dict:
	"""Intenta enviar un correo usando variables de entorno SMTP. Si no están presentes, no falla,
	solo devuelve lo que habría hecho."""
	smtp_host = os.getenv("SMTP_HOST")
	smtp_port = os.getenv("SMTP_PORT")
	smtp_user = os.getenv("SMTP_USER")
	smtp_pass = os.getenv("SMTP_PASS")

	result = {"sent": False, "reason": None}

	if not (smtp_host and smtp_port and smtp_user and smtp_pass):
		result["reason"] = "SMTP config incomplete; set SMTP_HOST, SMTP_PORT, SMTP_USER and SMTP_PASS to actually send emails."
		return result

	if not email_to or "@" not in email_to:
		result["reason"] = "Email destino inválido"
		return result

	msg = EmailMessage()
	msg["Subject"] = subject
	msg["From"] = smtp_user
	msg["To"] = email_to
	msg.set_content(body)

	try:
		with smtplib.SMTP(smtp_host, int(smtp_port), timeout=10) as s:
			s.starttls()
			s.login(smtp_user, smtp_pass)
			s.send_message(msg)
		result["sent"] = True
	except Exception as e:
		result["reason"] = str(e)

	return result


@app.route("/", methods=["GET"])
def index():
    success = request.args.get('success')
    error = request.args.get('error')
    return render_template('index.html', success=success, error=error)
@app.route("/health", methods=["GET"])
def health():
	return jsonify({"status": "ok"})


@app.route("/send-email", methods=["POST"])
def handle_send_email():
    subject = request.form.get("subject", "Sin asunto")
    message = request.form.get("message", "(vacío)")
    email_to = request.form.get("email_to", "").strip()
    
    if not email_to:
        return redirect(url_for('index', error='Por favor ingresa un correo destino'))
    
    res = send_email(subject, message, email_to)
    
    if res["sent"]:
        return redirect(url_for('index', success='true'))
    else:
        error_msg = res.get("reason", "Error desconocido")
        return redirect(url_for('index', error=error_msg))
if __name__ == "__main__":
	# Solo para desarrollo
	app.run(host="0.0.0.0", port=int(os.getenv("PORT", 5000)), debug=True)

