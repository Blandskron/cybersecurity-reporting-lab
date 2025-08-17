# 📖 Guía de Uso - Cybersecurity Reporting Lab

Este laboratorio educativo de ciberseguridad ha sido diseñado para enseñar cómo **detectar vulnerabilidades, generar métricas (KPIs) y redactar informes técnicos profesionales**. 
Integra una API vulnerable, scripts auxiliares, plantillas de informe y ejemplos de buenas/malas prácticas.

---

## 🚀 Instalación y despliegue

Clona el repositorio y levanta los servicios con Docker Compose:

```bash
git clone <repo-url>
cd cybersecurity-reporting-lab
docker compose up --build
```

La API quedará disponible en:  
👉 `http://localhost:8000`  
👉 Documentación Swagger en: `http://localhost:8000/docs`

---

## 🔗 Endpoints principales de la API

- `POST /auth/login` → Endpoint vulnerable de login (sin límite de intentos, sin MFA).  
- `POST /upload` → Carga insegura de archivos (no valida tipo ni extensión).  
- `GET /admin/users` → Usuarios con contraseñas almacenadas en texto plano.  
- `POST /metrics/incidents` → Registrar incidentes de seguridad.  
- `GET /metrics/summary` → Consultar resumen de KPIs de incidentes.  

Ejemplo de consulta de KPIs:
```bash
curl http://localhost:8000/metrics/summary
```

---

## 🛠️ Scripts de herramientas

### Report Checker
Evalúa la calidad de un informe redactado.

```bash
python tools/report_checker.py samples/sample_report_bueno.md
```

El script analiza:
- Estructura (resumen ejecutivo, hallazgos, recomendaciones).  
- Claridad del lenguaje.  
- Uso de KPIs.  
- Trazabilidad de responsables.  
- Presencia de voz pasiva y vaguedad.  

### KPI Loader
Permite registrar incidentes en la API para simular KPIs.

Modo manual:
```bash
python tools/kpi_loader.py --api http://localhost:8000 --kind critical --desc "Servidor expuesto sin parches"
```

Modo automático (versión extendida opcional):
```bash
python tools/kpi_loader.py --api http://localhost:8000 --incidents 10 --critical 3 --medium 5 --low 2
```

Luego consulta el resumen en:
```bash
curl http://localhost:8000/metrics/summary
```

---

## 📝 Plantillas y ejemplos

- `templates/plantilla_informe.md` → Plantilla para redactar informes técnicos.  
- `samples/sample_report_bueno.md` → Ejemplo de informe bien estructurado.  
- `samples/sample_report_malo.md` → Ejemplo de informe con deficiencias.  

---

## 🎓 Flujo de práctica recomendado

1. **Levantar la API** con `docker compose up`.  
2. **Generar incidentes** con `kpi_loader.py`.  
3. **Consultar KPIs** en `/metrics/summary`.  
4. **Redactar informe** en base a la plantilla.  
5. **Evaluar informe** con `report_checker.py`.  
6. **Ajustar redacción** hasta obtener un puntaje satisfactorio.  

---

## 📦 Colección de Postman

Incluye `postman_collection.json` con pruebas listas para importar en Postman.  

---

## 🎯 Objetivo final

Al finalizar el laboratorio, el estudiante habrá practicado:  
- Identificación de vulnerabilidades comunes.  
- Registro y análisis de KPIs de seguridad.  
- Redacción de informes técnicos profesionales.  
- Evaluación automática de la calidad de informes.  

---
