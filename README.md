# From Commit to Production — Ecosistema CI/CD con GitHub Actions (`GPTIC-2026-27-P02`)

Ecosistema DevOps reproducible basado en **GitHub Actions**, **Docker** y software libre (coste 0 €) que automatiza el ciclo completo desde un cambio en el repositorio hasta la validación y despliegue de una API REST demostradora en **FastAPI**.

---

## 📁 Estructura del repositorio

```text
├── app/
│   ├── __init__.py
│   └── main.py                 # API REST demostradora (endpoints /health e /items)
├── tests/
│   ├── __init__.py
│   └── test_main.py            # Suite de pruebas unitarias con Pytest
├── .github/
│   └── workflows/
│       └── ci.yml              # Pipeline de Integración Continua (Ruff + Pytest >= 80%)
├── .dockerignore               # Exclusiones para la construcción de la imagen Docker
├── .gitignore                  # Exclusiones de Git (incluye .env, .venv, cachés)
├── Dockerfile                  # Imagen multi-stage ligera y segura (usuario no-root)
├── docker-compose.yml          # Entorno de pruebas local reproducible con healthcheck
└── requirements.txt            # Dependencias fijadas del proyecto
```

## 🛠️ Stack tecnológico
Lenguaje y Framework: Python 3.14 + FastAPI + Uvicorn

Calidad y Testing: Ruff (linter/estilo) + Pytest + Pytest-cov (umbral mínimo obligatorio: 80 %)

 Contenedores: Docker (multi-stage build sobre debian:trixie-slim, usuario no-root) y Docker Compose

Orquestación CI/CD: GitHub Actions

## 🚀 Arranque y pruebas en local

### Opción A: Entorno virtual Python (venv)

Clonar el repositorio y situarse en `develop`:

```bash
git clone https://github.com/joseegb/GPT_integracion_continua.git
cd GPT_integracion_continua
git checkout develop
```

Crear y activar el entorno virtual.

Windows (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\activate
```

Linux / macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Instalar dependencias:

```bash
pip install -r requirements.txt
```

Ejecutar controles de calidad y tests (los mismos que ejecuta CI):

```bash
ruff check .
pytest --cov=app --cov-report=term-missing --cov-fail-under=80
```

Levantar el servidor de desarrollo:

```bash
uvicorn app.main:app --reload
```

- API disponible en http://localhost:8000
- Documentación interactiva Swagger en http://localhost:8000/docs
- Comprobación de estado en http://localhost:8000/health

### Opción B: Entorno contenedorizado con Docker Compose (un único comando)

Si tienes Docker Desktop (o Docker Engine) instalado, puedes levantar el entorno de pruebas aislado ejecutando:

```bash
docker compose up -d --build
```

Verifica el estado del servicio en http://localhost:8000/health (debe devolver `{"status":"ok","version":"0.1.0"}`).

Para detener y limpiar el entorno:

```bash
docker compose down
```


## 🌿 Flujo de trabajo Git (Gitflow) y reglas de contribución
Las ramas main y develop están protegidas mediante Rulesets en GitHub:

Prohibido hacer push directo o force push sobre main y develop.

Todo cambio debe desarrollarse en una rama nueva creada desde develop (feat/<nombre>, fix/<nombre>, docs/<nombre>).

Para integrar cambios en develop, abre una Pull Request verificando que:

Los 4 checks obligatorios del Ruleset finalizan en verde: CI (Ruff sin errores y cobertura Pytest >= 80 %), Bandit (análisis estático), Gitleaks (detección de secretos) y Trivy (vulnerabilidades de la imagen).

La PR cuenta con la revisión/aprobación de al menos 1 compañero del equipo.

### Convención de commits
Usamos Conventional Commits:

feat(scope): descripción — nueva funcionalidad o etapa del pipeline

fix(scope): descripción — corrección de errores

docs(scope): descripción — cambios en documentación (README.md, runbooks)

test(scope): descripción — adición o ajuste de pruebas

## 🔒 Gestión de secretos y seguridad
Ningún secreto o credencial debe subirse al repositorio. El archivo .env está excluido en .gitignore.

Los workflows de GitHub Actions operan bajo el principio de mínimo privilegio (permissions: contents: read por defecto) y utilizan GITHUB_TOKEN efímero o GitHub Secrets.

Controles automáticos en cada Pull Request: Gitleaks (detección de secretos), Bandit (análisis estático del código), Trivy (vulnerabilidades CRITICAL/HIGH en la imagen Docker) y Dependabot (actualización de dependencias).

## 📋 Estado de implementación del pipeline (Fase 3)
[x] 3.1 Repositorio, protección de ramas (main/develop) y aplicación demostradora con tests (100 % cobertura)

[x] 3.2 Entorno de pruebas local reproducible (Dockerfile multi-stage + docker-compose.yml) y gestión de secretos

[x] 3.3 Workflow de integración continua (ci.yml con Ruff y Pytest >= 80 %)

[x] 3.4 Análisis estático de seguridad (Bandit/Gitleaks) y gestión de dependencias (Dependabot)

[x] 3.5 Construcción y publicación de imagen Docker versionada en GHCR

[x] 3.6 Controles bloqueantes en PR y escaneo de vulnerabilidades en imagen (Trivy)

[x] 3.7 Despliegue continuo en entorno de pruebas y procedimiento de rollback

[x] 3.8 Registro de ejecuciones y dashboard de métricas

## 🔁 Despliegue continuo y rollback

Cada fusión en `develop` o `main` publica la imagen en GHCR y la despliega automáticamente en el entorno de pruebas, verificando `GET /health`. Si la verificación falla, se ejecuta un rollback automático a la imagen estable `:main` (tiempo de recuperación medido en la prueba 4.1: 9 segundos). El procedimiento manual está documentado en [`docs/ROLLBACK.md`](docs/ROLLBACK.md).
