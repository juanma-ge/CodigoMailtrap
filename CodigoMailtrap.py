import tkinter as tk
from tkinter import messagebox
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
import threading

class SMTPClient:
    def __init__(self, root):
        self.root = root
        self.root.title("Envío SMTP (Mailtrap/Sandbox)")
        
        frame_config = tk.LabelFrame(root, text="Configuración SMTP")
        frame_config.pack(fill="x", padx=10, pady=5)

        tk.Label(frame_config, text="HOST").grid(row=0, column=0)
        self.host = tk.Entry(frame_config, width=30)
        self.host.insert(0, "sandbox.smtp.mailtrap.io")
        self.host.grid(row=0, column=1, padx=5, pady=2)

        tk.Label(frame_config, text="PORT").grid(row=0, column=2)
        self.port = tk.Entry(frame_config, width=10)
        self.port.insert(0, "2525")
        self.port.grid(row=0, column=3, padx=5, pady=2)

        tk.Label(frame_config, text="USERNAME").grid(row=1, column=0)
        self.user = tk.Entry(frame_config, width=30)
        self.user.grid(row=1, column=1, padx=5, pady=2)

        tk.Label(frame_config, text="PASSWORD").grid(row=1, column=2)
        self.password = tk.Entry(frame_config, width=20, show="*")
        self.password.grid(row=1, column=3, padx=5, pady=2)

        tk.Label(frame_config, text="FROM").grid(row=2, column=0)
        self.sender = tk.Entry(frame_config, width=30)
        self.sender.grid(row=2, column=1, padx=5, pady=2)

        tk.Label(frame_config, text="TO").grid(row=2, column=2)
        self.receiver = tk.Entry(frame_config, width=30)
        self.receiver.grid(row=2, column=3, padx=5, pady=2)

        tk.Label(frame_config, text="SUBJECT").grid(row=3, column=0)
        self.subject = tk.Entry(frame_config, width=60)
        self.subject.grid(row=3, column=1, columnspan=3, padx=5, pady=2)

        frame_textos = tk.Frame(root)
        frame_textos.pack(fill="both", expand=True, padx=10, pady=5)

        frame_html = tk.LabelFrame(frame_textos, text="Cuerpo del correo (HTML)")
        frame_html.pack(side="left", fill="both", expand=True, padx=5)
        self.html_editor = tk.Text(frame_html, width=40, height=15)
        self.html_editor.pack(fill="both", expand=True)
        self.html_editor.insert("1.0", "<html>\n<body>\n<h2>Hola</h2>\n<p>Prueba desde Python.</p>\n</body>\n</html>")

        frame_log = tk.LabelFrame(frame_textos, text="Salida / Log")
        frame_log.pack(side="right", fill="both", expand=True, padx=5)
        self.log_area = tk.Text(frame_log, width=40, height=15, state="disabled", fg="blue")
        self.log_area.pack(fill="both", expand=True)

        self.btn_enviar = tk.Button(root, text="ENVIAR", bg="red", fg="white", command=self.iniciar_envio)
        self.btn_enviar.pack(side="right", padx=10, pady=10)

    def log(self, mensaje):
        self.log_area.config(state="normal")
        self.log_area.insert("end", f"{mensaje}\n")
        self.log_area.config(state="disabled")
        self.log_area.see("end")

    def iniciar_envio(self):
        self.btn_enviar.config(state="disabled")
        thread = threading.Thread(target=self.enviar_correo)
        thread.start()

    def enviar_correo(self):
        try:
            self.log("[INFO] Preparando envío...")
            
            msg = MIMEMultipart()
            msg['From'] = self.sender.get()
            msg['To'] = self.receiver.get()
            msg['Subject'] = self.subject.get()
            
            cuerpo_html = self.html_editor.get("1.0", "end")
            msg.attach(MIMEText(cuerpo_html, 'html'))

            self.log(f"[INFO] Conectando a {self.host.get()}:{self.port.get()}...")
            server = smtplib.SMTP(self.host.get(), int(self.port.get()))
            
            self.log("[INFO] LOGIN...")
            server.login(self.user.get(), self.password.get())
            
            self.log("[INFO] SEND...")
            server.sendmail(self.sender.get(), self.receiver.get(), msg.as_string())
            
            server.quit()
            self.log("[OK] Mensaje enviado. Revisa Mailtrap.")
            
        except Exception as e:
            self.log(f"[ERROR] {str(e)}")
        finally:
            self.btn_enviar.config(state="normal")

if __name__ == "__main__":
    root = tk.Tk()
    app = SMTPClient(root)
    root.mainloop()