# Canon imagePROGRAF TX-3100 — Manual de Mantenimiento Celupal Internacional

## Información general del equipo
- **Modelo:** Canon imagePROGRAF TX-3100 36"
- **Tipo de tinta:** Pigmentada (5 colores)
- **Ancho máximo:** 914 mm (36 pulgadas)
- **Resolución máxima:** 2400 x 1200 dpi
- **Uso recomendado:** CAD, GIS, mapas técnicos, planos de arquitectura
- **Distribuidor autorizado Celupal:** Sí

---

## Problema 1: Líneas finas en planos y planos CAD borrosas
**Síntomas:** Las líneas de 0.1mm o 0.2mm se imprimen gruesas o con bordes difusos
**Causa más común:** Resolución de impresión configurada en modo draft o estándar, o papel incorrecto

**Solución:**
1. En el driver Canon: cambiar de modo "Standard" a modo "High" o "Highest"
2. Verificar que se está usando papel Bond Celupal 90g (no papel reciclado de oficina)
3. Para planos CAD críticos: usar papel Celupal CAD Premium 90g (SKU: PCP-90-36) que tiene mayor blancura y mejor resolución de líneas finas
4. En AutoCAD: asegurarse de que el lineweight está configurado en "mm" no en "pixels"

**Tiempo estimado:** Ajuste de configuración 5 minutos

---

## Problema 2: Impresión lenta en archivos GIS grandes
**Síntomas:** Archivos de mapas GIS de 500MB+ toman más de 20 minutos en iniciar la impresión
**Causa:** El procesamiento del raster se hace en el PC, no en la impresora

**Solución:**
1. Instalar el RIP Celupal RIP Pro (incluido con la compra del equipo)
2. El RIP procesa el archivo en segundo plano y envía el trabajo procesado a la impresora
3. Para archivos GIS: reducir la resolución de impresión a 600 dpi (suficiente para mapas)
4. Dividir archivos de más de 1GB en secciones antes de imprimir

**Alternativa rápida:** Exportar desde QGIS/ArcGIS directamente a PDF antes de imprimir

---

## Problema 3: Tinta que se corre al tocar la impresión inmediatamente
**Síntomas:** La impresión sale húmeda y se mancha con el toque
**Causa:** Tiempo de secado insuficiente o papel no compatible con tinta pigmentada

**Solución:**
1. Aumentar el tiempo de secado en el driver: Driver → Configuración avanzada → Tiempo de secado → 3 minutos
2. Verificar que el papel tiene recubrimiento compatible con tinta pigmentada Canon
3. Papeles Celupal recomendados para tx-3100 con secado rápido:
   - Bond 90g CAD (secado: 30 segundos)
   - Plotter Premium 100g (secado: 45 segundos)
   - Satinado 150g (secado: 2–3 minutos)

---

## Uso típico en empresas cliente Celupal

| Sector | Uso principal | Papel recomendado |
|---|---|---|
| Arquitectura | Planos de construcción | Bond 75g o 90g |
| Ingeniería civil | Planos estructurales | Bond 90g CAD Premium |
| GIS / Cartografía | Mapas a color | Satinado 150g o Bond 90g |
| Diseño de interiores | Renders a color | Satinado 200g |
| Publicidad exterior | Bocetos y pruebas | Bond 90g |

---

## Mantenimiento preventivo

| Frecuencia | Acción |
|---|---|
| Cada 200 páginas | Limpieza de cabezales automática |
| Cada 800 páginas | Limpieza profunda + calibración |
| Cada 4 meses | Visita técnica Celupal |

---

## Perfiles ICC para Canon TX-3100

| Papel Celupal | Perfil ICC |
|---|---|
| Bond 90g | CN_TX3100_Bond90_v2.icc |
| Satinado 150g | CN_TX3100_Satin150_v3.icc |
| CAD Premium 90g | CN_TX3100_CAD90_v2.icc |
| Plotter Premium 100g | CN_TX3100_Plotter100_v1.icc |

Descarga en: Portal Celupal → Soporte → Canon → TX-3100 → Perfiles ICC
