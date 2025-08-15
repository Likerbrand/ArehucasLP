from gtts import gTTS
import os

# Texto que se convertirá en audio
texto = "Pumita es hora de ir a la cama."

# Lenguaje en el que se hablará (es para español)
lenguaje = 'es'

# Creamos el objeto gTTS
voz = gTTS(text=texto, lang=lenguaje, slow=False)

# Guardamos el archivo de audio
nombre_fichero = "pumita_a_la_cama.mp3"
voz.save(nombre_fichero)

print(f"¡Éxito! El audio se ha guardado como '{nombre_fichero}'")
