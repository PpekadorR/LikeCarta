# Sushi Like Web v2.3.2 — GitHub Pages

Versión web de Android v2.3.2, sin Cloudflare, sin dominio personalizado y sin compilación. No incluye Biko ni archivos de fuentes: utiliza la misma pila alternativa original (`system-ui, -apple-system, Arial, sans-serif`), normalmente Roboto en Android.

## Publicar
1. Descomprime el ZIP y sube **su contenido** a la raíz del repositorio GitHub (incluye `.nojekyll`).
2. Settings → Pages → Build and deployment → Deploy from a branch → `main` → `/ (root)` → Save. Si tu rama tiene otro nombre, selecciónala.
3. Abre la URL HTTPS que GitHub Pages muestra. No configures Custom domain ni Cloudflare.

## Carta y pedidos
Edita solo `menu.js` manteniendo `window.CARTA_MENU = { ... };` con JSON válido. La web consulta los precios al entrar, al volver a primer plano, cada 60 segundos en primer plano y antes de enviar a WhatsApp. No recarga el formulario. Los cambios en el carrito durante la sesión requieren aceptación; sin verificación en línea no se envía el pedido. La publicación y caché del proveedor pueden demorar. La app Android independiente no se actualiza desde esta web. Favoritos, carrito e historial guardados en el navegador; cambiar de origen o borrar datos puede perderlos. El historial registra pedidos preparados, no confirmados. WhatsApp: 56322122263. Los alias se muestran solo en el mensaje enviado a WhatsApp, no en la interfaz.

## Fotos
Las siete fotografías aportadas están incluidas en `img/hd/` con sus archivos originales. Las otras 13 usan los enlaces oficiales de sushilike.cl; si no cargan, se utiliza la imagen pequeña disponible o el título de la categoría. No se pudieron descargar las 13 fotos originales en el entorno de creación del ZIP. Para alojarlas localmente, ejecuta `python3 tools/descargar_fotos.py` en un equipo con Internet y vuelve a subir `photo-sources.js` e `img/hd/`. No es obligatorio para publicar. No hay fuentes externas.

## PWA
Instalable en navegadores compatibles, con carta en caché después de una primera carga correcta. WhatsApp requiere conexión. Las imágenes remotas se conservan en caché cuando se pueden cargar. La instalación requiere HTTPS y depende del navegador.
