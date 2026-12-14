# Dashboard de Métricas CI/CD (Tarea 3.8)

*Última actualización automática (UTC):* `2026-12-14T19:06:17.552772+00:00`

## Resumen de Indicadores (Catálogo 2.4)

| ID | Métrica | Valor Actual | Umbral Objetivo | Estado |
| :--- | :--- | :---: | :---: | :---: |
| **M-01** | Cobertura de pruebas unitarias | `100.0 %` | `>= 80 %` | Cumple |
| **M-02** | Tasa de éxito de tests unitarios | `100.0 %` | `100 %` | Cumple |
| **M-03** | Defectos de estilo / lint (Ruff) | `0` | `0` | Cumple |
| **M-04** | Vulnerabilidades CRITICAL/HIGH (Trivy) | `0` | `0` | Cumple |
| **M-05** | Secretos expuestos (Gitleaks) | `0` | `0` | Cumple |
| **M-06** | Duración media del pipeline | `48.2 s` | `<= 300 s (5 min)` | Cumple |
| **M-07** | Tasa de ejecuciones satisfactorias | `100.0 %` (50/50) | `>= 85 %` | Cumple |
| **M-09** | Tiempo de recuperación (Rollback) | `~20 s` | `< 300 s (5 min)` | Cumple |

## Últimas Ejecuciones Registradas (GitHub Actions)

| Workflow | Rama | Resultado | Duración (s) | Fecha (UTC) |
| :--- | :--- | :---: | :---: | :---: |
| CI - Integración Continua | `develop` | SUCCESS | 25.0 | 2026-12-14T19:03:48Z |
| Docker - Escaneo Trivy y Publicación GHCR | `develop` | SUCCESS | 61.0 | 2026-12-14T19:03:48Z |
| Security - Análisis Estático y Secretos | `develop` | SUCCESS | 25.0 | 2026-12-14T19:03:48Z |
| CI - Integración Continua | `feat/cd-deploy-rollback` | SUCCESS | 23.0 | 2026-12-14T19:01:53Z |
| Security - Análisis Estático y Secretos | `feat/cd-deploy-rollback` | SUCCESS | 21.0 | 2026-12-14T19:01:53Z |
| Docker - Escaneo Trivy y Publicación GHCR | `feat/cd-deploy-rollback` | SUCCESS | 51.0 | 2026-12-14T19:01:53Z |
| Docker - Escaneo Trivy y Publicación GHCR | `feat/cd-deploy-rollback` | SUCCESS | 57.0 | 2026-12-14T19:00:25Z |
| Security - Análisis Estático y Secretos | `feat/cd-deploy-rollback` | SUCCESS | 25.0 | 2026-12-14T19:00:25Z |
| CI - Integración Continua | `feat/cd-deploy-rollback` | SUCCESS | 33.0 | 2026-12-14T19:00:25Z |
| Docker - Escaneo Trivy y Publicación GHCR | `develop` | SUCCESS | 49.0 | 2026-12-04T10:23:08Z |
| CI - Integración Continua | `develop` | SUCCESS | 19.0 | 2026-12-04T10:23:08Z |
| Security - Análisis Estático y Secretos | `develop` | SUCCESS | 12.0 | 2026-12-04T10:23:08Z |
| Docker - Escaneo Trivy y Publicación GHCR | `dependabot/pip/httpx-gte-0.29.0` | SUCCESS | 98.0 | 2026-12-04T10:15:26Z |
| CI - Integración Continua | `dependabot/pip/httpx-gte-0.29.0` | SUCCESS | 39.0 | 2026-12-04T10:15:26Z |
| Security - Análisis Estático y Secretos | `dependabot/pip/httpx-gte-0.29.0` | SUCCESS | 47.0 | 2026-12-04T10:15:26Z |
| Security - Análisis Estático y Secretos | `dependabot/pip/setuptools-gte-84.2.1` | SUCCESS | 60.0 | 2026-12-04T10:15:22Z |
| CI - Integración Continua | `dependabot/pip/setuptools-gte-84.2.1` | SUCCESS | 65.0 | 2026-12-04T10:15:22Z |
| Docker - Escaneo Trivy y Publicación GHCR | `dependabot/pip/setuptools-gte-84.2.1` | SUCCESS | 96.0 | 2026-12-04T10:15:22Z |
| CI - Integración Continua | `dependabot/pip/bandit-gte-1.9.4` | SUCCESS | 78.0 | 2026-12-04T10:15:15Z |
| Security - Análisis Estático y Secretos | `dependabot/pip/bandit-gte-1.9.4` | SUCCESS | 45.0 | 2026-12-04T10:15:15Z |
