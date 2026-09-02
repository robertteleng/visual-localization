# Arquitectura ADAS · mapa de referencia

Esto es un **mapa mental**, no una tarea ni un bloque nuevo del plan. Sirve
para situar percepción, fusión, planificación, control y despliegue dentro de
un sistema físico completo.

![ADAS ECU Architecture](referencias/adas-ecu-architecture-gowthamraj-mahadevan.png)

Referencia visual de **Gowthamraj Mahadevan**, conservada con su firma y
marca de agua originales.

## Aspectos transversales

- restricciones de tiempo real: latencia, frecuencia, memoria, potencia y temperatura
- seguridad funcional y tolerancia a fallos (ISO 26262)
- ciberseguridad (ISO/SAE 21434)
- diagnóstico, observabilidad y degradación segura
- registro y reproducción de datos, métricas y validación
- versionado, actualizaciones OTA y compatibilidad entre hardware y software

## Dónde encaja mi trabajo

- **Aria Guard / Jetson:** sensores → adquisición → cómputo edge → percepción → HMI
- **Kalman:** localización/fusión y estimación del estado con incertidumbre
- **VO/VIO:** adquisición sincronizada → geometría/percepción → localización
- **Experiencia industrial:** sensores, comunicaciones, diagnóstico y actuadores

## Límites del esquema

La imagen agrupa varias funciones bajo “Algorithms”. En un sistema real
conviene distinguir percepción, localización/fusión, predicción, planificación
y control. Seguridad, diagnóstico y ciberseguridad tampoco son etapas finales:
atraviesan toda la arquitectura.
