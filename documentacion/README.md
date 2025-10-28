# 🎮 Videojuegos App - Documentación Completa

Sistema de notificaciones gaming con Flask, Docker, Jenkins y Kubernetes.

---

## 🚀 Inicio Rápido

### Requisitos Previos
- Python 3.8+ (para desarrollo local)
- Docker Desktop (recomendado)
- Git

### Opción 1: Ejecutar con Docker (Recomendado) ⭐

```powershell
# Clonar el repositorio
git clone <tu-repo-url>
cd videojuegos_app

# Configurar variables de entorno
cp .env.example .env
# Editar .env con tus credenciales SMTP

# Construir y ejecutar
docker build -t videojuegos_app:latest .
docker run -d --name videojuegos_app -p 5000:5000 --env-file .env videojuegos_app:latest

# Abrir en navegador
start http://localhost:5000
```

### Opción 2: Docker Compose (Desarrollo)

```powershell
# Configurar .env primero
cp .env.example .env

# Levantar servicios
docker compose up --build

# Acceder a la aplicación
start http://localhost:5000
```

### Opción 3: Desarrollo Local (Python)

**Windows PowerShell:**
```powershell
.\run_local.ps1
```

**Linux/WSL Bash:**
```bash
chmod +x run_local.sh
./run_local.sh
```

**Manual:**
```bash
# Crear entorno virtual
python -m venv .venv

# Activar entorno
# Windows:
.venv\Scripts\activate
# Linux/Mac:
source .venv/bin/activate

# Instalar dependencias
pip install -r requirements.txt

# Configurar variables de entorno
export FLASK_APP=app.py
export FLASK_ENV=development

# Ejecutar
flask run --host=0.0.0.0 --port=5000
```

---

## 🎨 Características

### Interfaz Gaming
- ✨ Diseño moderno con colores gaming (rojo, morado, negro)
- 🎭 Animaciones suaves y efectos visuales
- 📱 Responsive (Bootstrap 5)
- 🔤 Tipografías gaming (Orbitron + Rajdhani)
- ⚡ Loading states y feedback visual

### Funcionalidades
- 📧 Envío de correos vía SMTP (Gmail)
- 🏥 Health check endpoint (`/health`)
- 🎮 Interfaz intuitiva con formulario
- 🔒 Manejo seguro de credenciales (.env)
- 🐳 Dockerizado para fácil despliegue
- ✅ Tests unitarios incluidos

---

## 🔧 Configuración SMTP (Gmail)

### 1. Crear Contraseña de Aplicación en Gmail

1. Ir a [myaccount.google.com](https://myaccount.google.com/)
2. Seguridad → Verificación en 2 pasos (activar si no está)
3. Buscar "Contraseñas de aplicaciones"
4. Crear nueva contraseña para "Correo"
5. Copiar la contraseña generada

### 2. Configurar .env

```bash
# Archivo .env
PORT=5000

# SMTP Configuration
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USER=tu-email@gmail.com
SMTP_PASS=tu-contraseña-de-aplicacion-aqui
EMAIL_TO=destinatario@gmail.com
```

⚠️ **IMPORTANTE:** Nunca subas el archivo `.env` a Git. Usa `.env.example` como plantilla.

---

## 🧪 Testing

### Ejecutar Tests
```powershell
# Con pytest
pytest -v

# Con coverage
pytest --cov=app --cov-report=html
```

### Test Manual de Endpoints

**Health Check:**
```powershell
curl http://localhost:5000/health
# Respuesta: {"status":"ok"}
```

**Enviar Email (desde PowerShell):**
```powershell
$body = @{
    subject = "🎮 Test desde API"
    message = "Mensaje de prueba"
}
Invoke-WebRequest -Uri 'http://localhost:5000/send-email' -Method POST -Body $body
```

---

## 🐳 Docker

### Comandos Útiles

**Ver contenedores activos:**
```bash
docker ps
```

**Ver logs:**
```bash
docker logs videojuegos_app -f
```

**Detener contenedor:**
```bash
docker stop videojuegos_app
docker rm videojuegos_app
```

**Reconstruir imagen:**
```bash
docker build -t videojuegos_app:latest .
```

**Ejecutar con variables de entorno:**
```bash
docker run -d \
  --name videojuegos_app \
  -p 5000:5000 \
  -e SMTP_HOST=smtp.gmail.com \
  -e SMTP_PORT=587 \
  -e SMTP_USER=tu-email@gmail.com \
  -e SMTP_PASS=tu-password \
  -e EMAIL_TO=destinatario@gmail.com \
  videojuegos_app:latest
```

---

## ☸️ Kubernetes (Próximamente)

### Requisitos
- Minikube o Docker Desktop con Kubernetes habilitado
- kubectl instalado

### Despliegue
```bash
# Aplicar manifests
kubectl apply -f kubernetes/deployment.yaml
kubectl apply -f kubernetes/service.yaml

# Ver pods
kubectl get pods

# Ver servicio
kubectl get svc

# Port forward
kubectl port-forward service/videojuegos-app-service 8080:80
```

---

## 🔄 CI/CD con Jenkins (Próximamente)

El proyecto incluye un `Jenkinsfile` básico para:
- Build automático de imagen Docker
- Ejecución de tests
- Push a Artifactory (configurable)

---

## 🌐 Despliegue en Render.com

### Pasos

1. **Subir código a GitHub**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git remote add origin <tu-repo-url>
   git push -u origin main
   ```

2. **Conectar en Render**
   - Ir a [render.com](https://render.com/)
   - New → Web Service
   - Conectar repositorio GitHub
   - Render detectará automáticamente el Dockerfile

3. **Configurar Variables de Entorno**
   - SMTP_HOST: `smtp.gmail.com`
   - SMTP_PORT: `587`
   - SMTP_USER: `tu-email@gmail.com`
   - SMTP_PASS: `tu-contraseña-de-aplicacion`
   - EMAIL_TO: `destinatario@gmail.com`

4. **Desplegar**
   - Click en "Create Web Service"
   - Esperar build (~5 min)
   - Obtener URL pública

---

## 📁 Estructura del Proyecto

```
videojuegos_app/
├── app.py                  # Aplicación Flask principal
├── Dockerfile              # Imagen Docker
├── docker-compose.yml      # Compose para desarrollo
├── requirements.txt        # Dependencias Python
├── .env                    # Variables de entorno (NO subir a Git)
├── .env.example            # Plantilla de variables
├── .gitignore              # Archivos ignorados por Git
├── Jenkinsfile             # Pipeline CI/CD
├── run_local.ps1           # Script PowerShell
├── run_local.sh            # Script Bash
├── ESTADO_PROYECTO.md      # Estado actual del proyecto
├── templates/
│   ├── base.html           # Template base con estilos
│   └── index.html          # Página principal
├── tests/
│   └── test_app.py         # Tests unitarios
├── kubernetes/
│   ├── deployment.yaml     # Deployment K8s
│   └── service.yaml        # Service K8s
└── documentacion/
    └── README.md           # Este archivo
```

---

## 🐛 Troubleshooting

### Error: "Failed to connect to SMTP server"
- Verificar que SMTP_HOST y SMTP_PORT sean correctos
- Confirmar que la contraseña de aplicación de Gmail sea válida
- Verificar que la verificación en 2 pasos esté activa en Gmail

### Error: "Port 5000 already in use"
- Detener el contenedor existente: `docker stop videojuegos_app`
- O usar otro puerto: `docker run -p 8080:5000 ...`

### Error: "Module not found"
- Activar el entorno virtual: `.venv\Scripts\activate`
- Instalar dependencias: `pip install -r requirements.txt`

### Docker build lento
- Primera vez tarda más (~2 min)
- Builds siguientes usan cache (~10 seg)

---

## 📊 Endpoints de la API

| Método | Ruta | Descripción | Respuesta |
|--------|------|-------------|-----------|
| GET | `/` | Página principal | HTML |
| GET | `/health` | Health check | `{"status":"ok"}` |
| POST | `/send-email` | Enviar correo | Redirect a `/` con status |

### POST /send-email

**Body (form-data):**
```json
{
  "subject": "Asunto del correo",
  "message": "Contenido del mensaje"
}
```

**Respuesta exitosa:**
Redirect a `/?success=true`

**Respuesta con error:**
Redirect a `/?error=mensaje-de-error`

---

## 🔒 Seguridad

### Buenas Prácticas Implementadas
- ✅ Variables sensibles en `.env` (no en código)
- ✅ `.env` excluido de Git mediante `.gitignore`
- ✅ `.env.example` como plantilla sin datos sensibles
- ✅ Contraseña de aplicación de Gmail (no contraseña principal)
- ✅ SMTP con TLS/STARTTLS

### Recomendaciones
- 🔐 Rotar contraseñas periódicamente
- 🚫 Nunca commitear credenciales
- 🔒 Usar secretos en producción (Render secrets, K8s secrets)
- 🛡️ Validar inputs del usuario

---

## 📚 Recursos

- [Flask Documentation](https://flask.palletsprojects.com/)
- [Docker Documentation](https://docs.docker.com/)
- [Bootstrap 5](https://getbootstrap.com/)
- [Render Deployment](https://render.com/docs)
- [Gmail App Passwords](https://support.google.com/accounts/answer/185833)

---

## 🤝 Contribución

1. Fork el proyecto
2. Crear branch (`git checkout -b feature/nueva-funcionalidad`)
3. Commit cambios (`git commit -m 'Agregar nueva funcionalidad'`)
4. Push al branch (`git push origin feature/nueva-funcionalidad`)
5. Abrir Pull Request

---

## 📝 Licencia

Este proyecto es de código abierto y está disponible bajo la licencia MIT.

---

## 👨‍💻 Autor

Desarrollado con ❤️ para el curso de DevOps y despliegue de aplicaciones.

**Stack:**
- 🐍 Python + Flask
- 🐳 Docker + Docker Compose
- ☸️ Kubernetes
- 🔄 Jenkins + Artifactory
- 🎨 Bootstrap 5
- ☁️ Render.com

---

## 📞 Soporte

Si tienes problemas o preguntas:
1. Revisa la sección de Troubleshooting
2. Consulta el archivo `ESTADO_PROYECTO.md`
3. Abre un issue en GitHub

---

**🎮 ¡Disfruta del gaming!**
