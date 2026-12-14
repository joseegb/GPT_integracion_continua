# Procedimiento de Rollback Operativo (< 5 minutos)

## 1. Rollback Automático en Pipeline (CD)
Durante la ejecución del workflow `.github/workflows/cd.yml`, tras desplegar la nueva imagen desde `ghcr.io`, se ejecuta una comprobación de salud (`GET /health`).
* Si la respuesta HTTP no es `200 OK` tras 4 segundos de arranque, el pipeline detiene y elimina el contenedor fallido.
* De forma inmediata descarga y levanta la última imagen estable etiquetada (`main` o último tag `v*.*.*` válido) y verifica de nuevo `GET /health`.
* **Tiempo estimado de recuperación (RTO):** ~15–25 segundos.

## 2. Rollback Manual de Emergencia (Entorno Local / Docker Compose)
En caso de detectar una incidencia funcional tras el despliegue, cualquier miembro del equipo puede revertir a una versión anterior en menos de 2 minutos:

1. **Identificar el SHA o etiqueta estable anterior** en GitHub → pestaña *Packages* (`sha-<commit>` o tag `vX.Y.Z`).
2. **Detener el contenedor actual y levantar la versión estable:**
   ```bash
   docker stop gptic-api-test && docker rm gptic-api-test
   docker pull ghcr.io/joseegb/gpt_integracion_continua:<ETIQUETA_ESTABLE>
   docker run -d --name gptic-api-test -p 8000:8000 ghcr.io/joseegb/gpt_integracion_continua:<ETIQUETA_ESTABLE>