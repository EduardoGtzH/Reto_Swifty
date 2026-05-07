# CTF Challenge: Voces del Más Allá 📻

Reto de categoría **Esteganografía / Análisis Forense (Audio)**.
*"Hay mensajes que no están hechos para ser escuchados, sino para ser vistos."*

## 📝 Lore (Para el jugador)
> "Nuestras antenas de radioaficionado interceptaron esta transmisión anoche en onda corta. Quienquiera que lo envió, cifró el mensaje usando tecnología de la Guerra Fría. Suena a simple estática, pero nuestro equipo de inteligencia jura que hay un mensaje visual oculto en el ruido. Encuéntralo."

## 🛠️ Despliegue Local (Para el Organizador)
1. Instala los requerimientos: `pip install numpy scipy pillow`.
2. Ejecuta `make setup` para sintetizar el archivo `.wav`.
3. Empaqueta **solo** `voces_ocultas.wav` en un ZIP y entrégalo a los jugadores.
4. Ejecuta `make clean` en tu máquina para mantener el repositorio Git limpio.

## 💡 Write-up (Guía de Resolución)

**Paso 1: Análisis Acústico**
Al reproducir `voces_ocultas.wav` en cualquier reproductor convencional, el jugador solo escuchará una serie de pitidos agudos y estática que lastima los oídos. No hay código Morse ni voces invertidas.

**Paso 2: Herramientas Adecuadas**
El jugador debe deducir que la pista está en las frecuencias del sonido. Para ello, debe utilizar un software de análisis de espectro de audio, como **Audacity** (gratuito) o **Sonic Visualiser**.

**Paso 3: Revelando el Espectrograma**
Si usa Audacity:
1. Arrastra el archivo `.wav` al programa.
2. Hace clic en la pequeña flecha hacia abajo junto al nombre de la pista (a la izquierda).
3. Selecciona la opción **"Espectrograma"** (Spectrogram) en lugar de "Forma de onda" (Waveform).



**Paso 4: Captura de la Bandera**
Al cambiar la vista, la estática se representa visualmente separando el sonido por frecuencias (Hz). Las ondas senoidales inyectadas por nuestro script pintarán letras brillantes directamente sobre la línea de tiempo.

**Flag esperada:** `flag{4ud10_3sp3ctr0_m4g1c}`
