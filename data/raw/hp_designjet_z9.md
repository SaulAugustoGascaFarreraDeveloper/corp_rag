# HP DesignJet Z9+ — Manual de Mantenimiento Celupal Internacional

## Información general del equipo
- **Modelo:** HP DesignJet Z9+ 44"
- **Tipo de tinta:** Pigmentada (9 colores)
- **Ancho máximo:** 1118 mm (44 pulgadas)
- **Resolución máxima:** 2400 x 1200 dpi
- **Distribuidor autorizado Celupal:** Sí — soporte técnico disponible

---

## Problema 1: Banding horizontal en la impresión
**Síntomas:** Líneas horizontales visibles cada 2–4 cm a lo largo de la impresión
**Causa más común:** Cabezales obstruidos, especialmente en canales cyan o magenta
**Frecuencia:** Alta — uno de los reportes más comunes en el soporte Celupal

**Solución paso a paso:**
1. Ir a Panel de Control → Herramientas → Limpieza de cabezales
2. Ejecutar limpieza **nivel 2** (el nivel 1 es insuficiente para banding visible)
3. Imprimir página de diagnóstico y verificar patrón de nozzles
4. Si persiste después de 2 limpiezas: ejecutar purga manual desde menú de servicio (código de acceso: `*#0099#`)
5. Reemplazar tinta de limpieza Celupal CL-100 si el depósito está bajo

**Insumos requeridos:** Tinta de limpieza Celupal CL-100 (SKU: CL-100-HP)
**Tiempo estimado:** 15–20 minutos
**Escalar a técnico si:** El banding persiste después de 3 ciclos de limpieza

---

## Problema 2: Error "Cabezal fuera de alineación"
**Síntomas:** Mensaje en pantalla, colores ligeramente desplazados entre sí
**Causa más común:** Cambio brusco de temperatura ambiental o papel de gramaje incorrecto

**Solución paso a paso:**
1. Asegurarse de que el papel cargado sea el mismo que se usará para imprimir
2. Panel de Control → Calibración → Alineación de cabezales
3. Usar papel Celupal Bond 90g para la calibración (no usar papel reciclado)
4. El proceso toma ~8 minutos y consume ~30 cm de papel

**Insumos requeridos:** Papel Bond 90g Celupal (SKU: PB-90-24)
**Tiempo estimado:** 10 minutos

---

## Problema 3: Papel atascado dentro del plotter
**Síntomas:** El equipo detiene la impresión, alarma sonora, mensaje "Paper jam"
**Causa más común:** Papel húmedo, gramaje fuera de especificación, o carga incorrecta

**Solución paso a paso:**
1. NO jalar el papel con fuerza — puede dañar el mecanismo de rodillos
2. Apagar el equipo completamente (no solo standby)
3. Abrir panel frontal inferior
4. Retirar el papel con movimiento suave hacia adelante
5. Revisar que no queden fragmentos de papel en los rodillos
6. Reiniciar y cargar papel correctamente (verificar guías laterales)

**Papeles compatibles (Celupal):**
- Bond 75g–90g
- Satinado 150g–200g
- Canvas hasta 380g
- Vinilo autoadhesivo Celupal VA-100

**Tiempo estimado:** 10–15 minutos

---

## Mantenimiento preventivo recomendado por Celupal

| Frecuencia | Acción |
|---|---|
| Cada 500 páginas | Limpieza de cabezales nivel 1 |
| Cada 1,500 páginas | Limpieza de cabezales nivel 2 + revisión de rodillos |
| Cada 6 meses | Visita técnica presencial Celupal |
| Anual | Sustitución de tinta de limpieza + revisión general |

---

## Perfiles ICC recomendados por Celupal para HP Z9+

| Papel | Perfil ICC | Descarga |
|---|---|---|
| Satin 200g Celupal | HP_Z9_Satin200_v3.icc | Portal Celupal → Descargas |
| Baryta 315g Celupal | HP_Z9_Baryta315_v2.icc | Portal Celupal → Descargas |
| Canvas 380g Celupal | HP_Z9_Canvas380_v1.icc | Portal Celupal → Descargas |
| Bond 90g Celupal | HP_Z9_Bond90_v4.icc | Portal Celupal → Descargas |

---

## Contacto soporte técnico Celupal
- **Línea directa:** 800-CELUPAL (800-235-8725)
- **WhatsApp técnico:** +52 55 4891 2200
- **Email:** soporte.tecnico@celupal.com.mx
- **Horario:** Lunes a viernes 8:00–18:00, Sábado 9:00–14:00
