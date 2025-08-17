# Falta de control de intentos en /auth/login

## Resumen técnico
Se identificó ausencia de limitación de intentos y MFA en el endpoint de autenticación, lo que facilita ataques de fuerza bruta.

## Evidencia técnica
Se enviaron múltiples intentos fallidos con respuestas HTTP 200 persistentes. Se usó Burp Suite e interacciones con `POST /auth/login` para observar la ausencia de bloqueos.

## Impacto potencial
Acceso no autorizado a cuentas, exposición de información y escalamiento de privilegios.

## Recomendación técnica
Implementar rate limiting con bloqueo progresivo, MFA obligatorio para administradores y códigos de error apropiados (401/403).

## Trazabilidad y seguimiento
- Responsable: SecOps
- Prioridad: Alta
- Plazo: 30 días
- Métricas/Indicadores: Disminución de intentos de login fallidos y ausencia de cuentas comprometidas.
