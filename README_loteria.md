# Mi Lotería de Navidad 2026

Primera versión del dashboard móvil. Los números se almacenan en localStorage y pueden exportarse/importarse.

## Publicación
Sube `index.html` y `resultados.json` a la raíz de tu repositorio público. En Settings > Pages, selecciona Deploy from a branch, `main` y `/ (root)`.

## IMPORTANTE: automatización pendiente
Esta entrega NO incluye aún un extractor operativo de SELAE ni un flujo de GitHub Actions. El archivo `resultados.json` es un marcador vacío, NO contiene premios reales. La web nunca declara premios ni ausencia de premio con ese marcador.

Para activar la automatización hay que implementar y probar una lectura fiable de las diez tablas y un cálculo completo de aproximaciones, centenas, terminaciones, reintegros y pedrea, contrastado con la lista oficial final. No publicar resultados parciales como definitivos.

Formato de datos: `status` = pending/provisional/final, `complete` = boolean, `updatedAt` = fecha ISO, `prizes` = mapa de número de cinco cifras a importe TOTAL por décimo en euros. Solo se muestran importes si status=final y complete=true.

**Privacidad:** No subir `mis-decimos-privados.json` al repositorio. Cada navegador mantiene su propia lista.
