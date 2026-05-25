# Epson SC-P9000 — Manual de Mantenimiento Celupal Internacional

## Información general del equipo
- **Modelo:** Epson SureColor SC-P9000 44"
- **Tipo de tinta:** UltraChrome HDX (10 colores, pigmentada)
- **Ancho máximo:** 1118 mm (44 pulgadas)
- **Resolución máxima:** 2880 x 1440 dpi
- **Distribuidor autorizado Celupal:** Sí

---

## Problema 1: Colores desaturados o dominante de color incorrecto
**Síntomas:** Los amarillos tienen dominante verde, los rojos se ven apagados, impresión general sin vida
**Causa más común:** Perfil ICC incorrecto para la combinación papel/tinta utilizada
**Frecuencia:** Muy alta — el error más reportado en SC-P9000

**Solución paso a paso:**
1. Verificar qué perfil ICC está seleccionado en el RIP o en el driver de impresión
2. Ir a Portal Celupal → Descargas → Perfiles ICC → SC-P9000
3. Descargar el perfil correspondiente al papel que se está usando
4. Instalar el perfil en el sistema operativo (doble clic en Windows, arrastrar a ColorSync en Mac)
5. En el driver de impresión: seleccionar "Gestión de color por aplicación" y asignar el perfil
6. Realizar impresión de prueba con imagen de referencia (disponible en portal Celupal)

**Si el problema persiste:** Recalibrar con espectrofotómetro X-Rite i1Pro (disponible en renta por Celupal)
**Tiempo estimado:** 30 minutos (incluyendo impresión de prueba)

---

## Problema 2: Tinta negra mate vs negra foto — impresión incorrecta
**Síntomas:** Al cambiar entre papel brillante y mate, los negros se ven grises o sin profundidad
**Causa:** La SC-P9000 usa dos negros distintos: Photo Black (brillo) y Matte Black (mate). El cambio automático no siempre funciona correctamente.

**Solución:**
1. En el driver, seleccionar manualmente el tipo de negro según el papel:
   - Papeles brillantes / satinados / baryta → **Photo Black**
   - Papeles mate / fine art / canvas → **Matte Black**
2. El cambio de negro consume tinta de limpieza — es normal escuchar el proceso (~2 minutos)
3. Nunca interrumpir el proceso de cambio de negro

**Tip Celupal:** Para clientes que imprimen tanto en brillante como en mate en el mismo día, recomendamos agendar todos los trabajos en brillante por la mañana y los de mate por la tarde para minimizar cambios de negro.

---

## Problema 3: Nozzle check incompleto (canales faltantes)
**Síntomas:** Al imprimir el patrón de diagnóstico, uno o más canales aparecen incompletos o con huecos
**Causa:** Cabezales parcialmente obstruidos por tinta seca

**Solución:**
1. Ejecutar limpieza de cabezales: Configuración → Mantenimiento → Limpieza de cabezal
2. Imprimir nozzle check después de cada limpieza
3. Si después de 3 limpiezas el canal no se recupera: ejecutar **Power Cleaning** (consume más tinta pero es más efectivo)
4. Si el canal sigue faltando: posible daño físico en el cabezal — escalar a técnico Celupal

**Advertencia:** El Power Cleaning consume aproximadamente 15% del nivel de tinta. No ejecutar si los cartuchos están por debajo del 20%.

---

## Mantenimiento preventivo recomendado

| Frecuencia | Acción |
|---|---|
| Cada 300 páginas | Nozzle check + limpieza suave si necesario |
| Cada 1,000 páginas | Limpieza completa de cabezales + revisión de perfiles ICC |
| Cada 3 meses | Actualización de drivers y firmware (portal Epson) |
| Cada 6 meses | Visita técnica Celupal — revisión general |

---

## Perfiles ICC recomendados para Epson SC-P9000

| Papel Celupal | Tinta | Perfil ICC |
|---|---|---|
| Satin 200g | Photo Black | EP9000_Satin200_PK_v4.icc |
| Baryta 315g | Photo Black | EP9000_Baryta315_PK_v3.icc |
| Fine Art Cotton 300g | Matte Black | EP9000_FineArt300_MK_v2.icc |
| Bond 90g | Matte Black | EP9000_Bond90_MK_v3.icc |
| Canvas 380g | Matte Black | EP9000_Canvas380_MK_v1.icc |

---

## Compatibilidad de papeles Celupal con SC-P9000

✅ **Totalmente compatibles:**
- Satin 150g, 200g, 260g
- Baryta 315g
- Fine Art Cotton 300g
- Bond 75g, 90g
- Canvas 380g
- Fotográfico Premium 270g

⚠️ **Compatibles con configuración especial:**
- Vinilo autoadhesivo VA-100 (requiere ajuste de tensión de cabezal)
- Papel tapiz 180g (velocidad de impresión reducida al 60%)

❌ **No recomendados:**
- Papeles con recubrimiento de cera
- Papel reciclado de oficina
- Papeles de menos de 60g

---

## Contacto soporte técnico Celupal
- **Línea directa:** 800-CELUPAL
- **WhatsApp técnico:** +52 55 4891 2200
- **Técnico especialista Epson:** Luis Hernández — luis.hernandez@celupal.com.mx
