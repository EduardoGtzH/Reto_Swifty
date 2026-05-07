from PIL import Image, ImageDraw, ImageFont
import numpy as np
import scipy.io.wavfile as wav

# Configuración del reto
flag = "pawnteras{K4nY3_W3sT_iS_4_K1nG}"
archivo_salida = "Shake_it_off.wav"

# 1. Crear una imagen pequeña con el texto
ancho_img = len(flag) * 6 + 10 
alto_img = 15
img = Image.new('L', (ancho_img, alto_img), color=0)
draw = ImageDraw.Draw(img)
# Usamos la fuente por defecto para evitar problemas multiplataforma
draw.text((5, 2), flag, fill=255)

# 2. Escalar la imagen para hacerla legible en el espectrograma
img = img.resize((ancho_img * 15, alto_img * 15), Image.Resampling.NEAREST)
# Volteamos la imagen porque las frecuencias bajas (Y=0) están abajo en el espectrograma
img = img.transpose(Image.FLIP_TOP_BOTTOM) 

pixels = np.array(img)
alto_final, ancho_final = pixels.shape

# 3. Configuración de Audio (Síntesis Aditiva)
sample_rate = 44100
duracion_columna = 0.01 # Segundos de duración por columna de píxeles
freq_min = 500          # Frecuencia más baja (Hz)
freq_max = 10000        # Frecuencia más alta (Hz)

audio_total = np.array([])
t = np.linspace(0, duracion_columna, int(sample_rate * duracion_columna), endpoint=False)

print("🎵 Generando frecuencias de audio... (Esto puede tomar unos 10 segundos)")

for col in range(ancho_final):
    col_audio = np.zeros_like(t)
    for row in range(alto_final):
        if pixels[row, col] > 0: # Si hay un píxel blanco
            # Mapear la altura del píxel a una frecuencia
            freq = freq_min + (row / alto_final) * (freq_max - freq_min)
            # Añadir la onda senoidal
            col_audio += np.sin(2 * np.pi * freq * t)
    
    # Normalizar la columna de audio para evitar distorsión (clipping)
    if np.max(np.abs(col_audio)) > 0:
        col_audio = col_audio / np.max(np.abs(col_audio))
        
    audio_total = np.concatenate((audio_total, col_audio))

# 4. Guardar archivo final
audio_total = np.int16(audio_total / np.max(np.abs(audio_total)) * 32767)
wav.write(archivo_salida, sample_rate, audio_total)
print(f"✅ ¡Esteganografía lista! Archivo '{archivo_salida}' generado.")
