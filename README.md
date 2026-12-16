# Web Fideo5M — automatización de vídeos y formulario

Archivos listos para subir al repo `fideo5m/fideo5mytoficial` (GitHub Pages).

## Qué hay aquí

- `index.html` — tu web actual con dos cambios:
  1. **Formulario conectado con FormSubmit**: al enviar, el mensaje llega a
     `5mfideoman@gmail.com`. Al volver a la web sale el toast de confirmación.
  2. **Marcadores `<!-- AUTO:VIDEO ... -->` y `<!-- AUTO:SHORTS ... -->`** en la
     sección de vídeos: ahí es donde el script mete los vídeos nuevos.
- `scripts/update_videos.py` — mira tu canal de YouTube y mete en `index.html`
  el último vídeo largo y los últimos 3 Shorts. Sin clave de API.
- `.github/workflows/update-videos.yml` — GitHub Action que corre el script
  cada día a las 08:00 UTC y publica los cambios sola. También se puede lanzar
  a mano desde la pestaña Actions.

Probado el 16 dic 2026: el script pone el vídeo de primera persona y los
Shorts del facilito, el doble 48 y el susto de Chori.

## Cómo subirlo (desde el navegador, sin programas)

1. Entra en https://github.com/fideo5m/fideo5mytoficial
2. Botón **Add file > Upload files** y arrastra `index.html` (te pedirá
   reemplazar el que hay: acepta).
3. Repite con la carpeta `.github` y con la carpeta `scripts` (se pueden
   arrastrar carpetas enteras).
4. En cada subida, pulsa el botón verde **Commit changes**.

## Activar el formulario (solo la primera vez)

1. Cuando todo esté subido, entra en tu web y envía un mensaje de prueba
   desde el formulario de contacto.
2. Te llegará un correo de FormSubmit a `5mfideoman@gmail.com` pidiendo
   confirmar: pulsa **Confirm** (o el enlace que ponga).
3. A partir de ahí, cada mensaje del formulario te llega directo al correo.

## Comprobar que la automatización funciona

1. En el repo: pestaña **Actions > Update videos > Run workflow**.
2. Espera un minuto: si hay vídeos nuevos, verás un commit
   "Actualizar vídeos de YouTube" y la web se actualiza sola en unos minutos.
