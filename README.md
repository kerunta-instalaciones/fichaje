# Fichaje KERUNTA · app del móvil (PWA)

Cáscara instalable (iPhone y Android, sin tiendas) de la página de fichar de `../fichaje-google/`.
Solo contiene página, icono y manifest: los fichajes siguen yendo a Google Apps Script y a la hoja.

- Enlace de cada trabajador: `https://<cuenta>.github.io/<repo>/?s=<id de implementación>&t=<clave>`.
  La app guarda `s` y `t` en el móvil y abre `script.google.com/macros/s/<s>/exec?t=<t>` a pantalla completa.
- Los enlaces los genera la hoja: `appMovil()` en `Codigo.gs` (vacía = enlaces directos a Google).
- Iconos: `python3 generar_iconos.py`. Si cambias archivos, sube `CACHE` en `sw.js` (fichaje-v2…).

---
© 2026 Mario. Todos los derechos reservados. Prohibida su copia, modificación, distribución o uso sin autorización escrita del autor. Uso autorizado: KERUNTA INSTALACIONES S.L. Ver [AVISO-LEGAL.md](AVISO-LEGAL.md).
