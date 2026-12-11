# Sushi Like Web PWA v2.0

Adaptación directa de Sushi Like Android v1.2 para GitHub Pages. No requiere Node, compilación, base de datos ni Colab.

## Publicación

1. Descomprime el ZIP. Sube **el contenido del ZIP** a la raíz del repositorio (no una carpeta contenedora). Conserva `img/` y `.nojekyll`.
2. En GitHub entra a Settings → Pages → Build and deployment. Selecciona Deploy from a branch, rama `main` y carpeta `/ (root)`. Guarda.
3. Abre la URL HTTPS que GitHub muestra al finalizar la publicación. Comprueba el carrito y el número de WhatsApp antes de compartir el sitio.
4. Si deseas usar `carta.sushilike.cl`, configura ese dominio en Settings → Pages → Custom domain y actualiza el DNS con tu proveedor siguiendo las instrucciones de GitHub. Si ya hay otro alojamiento en producción, prueba primero la URL de GitHub Pages. No se incluye CNAME para evitar cambiar accidentalmente la configuración existente. Activa Enforce HTTPS cuando esté disponible.

## Contenido y configuración

- `menu.js`: 165 productos y 20 categorías; nombres, precios, ingredientes y alias de la v1.2. Para actualizar precios modifica este archivo. Los clientes deben volver a abrir o recargar la página con conexión para obtener el menú nuevo. Si un producto cambia de nombre, categoría o alias, sus referencias guardadas anteriores pueden dejar de coincidir; no se sustituye por un producto distinto.
- `config.js`: WhatsApp `56322122263`, según el código original entregado; delivery gratuito sobre $18.000. El despacho bajo ese monto se confirma por WhatsApp.
- `app.js`, `style.css`, `index.html`: interfaz y lógica de la carta.
- `manifest.webmanifest`, `sw.js`, `pwa.js`: instalación, iconos, aviso sin conexión y caché. Los recursos se solicitan nuevamente en línea y se usa la última copia si no hay conexión. Para cambios grandes de interfaz, actualiza el identificador de CACHE en `sw.js` y la lista FILES si agregas recursos necesarios sin conexión.
- `font.css`: punto de configuración de Biko. La versión Android entregada no contenía los archivos de la fuente. Se conserva `font-family: Biko` con una alternativa del sistema. Si dispones de la fuente con permiso de uso web, sube los archivos a `fonts/` y activa las reglas de `font.css` con los nombres y pesos correctos. Agrega esos recursos a FILES en `sw.js` para la primera carga sin conexión.

## Uso

- Android: navegador compatible, menú → Instalar aplicación / Agregar a pantalla de inicio.
- iPhone: Safari → Compartir → Agregar a inicio.
- También se puede utilizar directamente desde el navegador en móviles, tablets y computadores.
- Carrito, favoritos, datos del formulario e historial se guardan en el almacenamiento local de ese navegador y origen. No se sincronizan con otros dispositivos ni con la aplicación APK. No representan pedidos confirmados por el restaurante.
- Los alias solo se muestran en el texto preparado para WhatsApp. No son secretos: forman parte de los datos JavaScript públicos. El cliente debe confirmar el envío dentro de WhatsApp.
- La carta se puede consultar sin conexión tras una primera carga correcta; los pedidos necesitan Internet.

## Verificación

Sintaxis JavaScript comprobada con Node. Prueba de interfaz en Chromium con recursos de código incrustados y almacenamiento simulado: 165 productos, 111 alias, favoritos, carrito, datos de entrega, URL de WhatsApp interceptada sin enviar un pedido real, historial, repetición y anchos 320/390/768/1440. La política del navegador del entorno impidió abrir el servidor local HTTP; no se verificó la instalación real de PWA ni el service worker funcionando desde HTTPS. Compruébalos en GitHub Pages después de publicar.
