import vlc
import time
import keyboard  # para detectar tecla

def play_video_timed(path, tempo_limite):
    player = vlc.MediaPlayer(path)
    player.play()

    inicio = time.time()

    while True:
        tempo_atual = time.time() - inicio

        # ESCAPAR (tecla A)
        if keyboard.is_pressed('a'):
            player.stop()
            return "ESCAPE"

        # MORRER (tempo acabou)
        if tempo_atual >= tempo_limite:
            player.stop()
            return "DEATH"

        # SAIR
        if keyboard.is_pressed('q'):
            player.stop()
            return "QUIT"

        time.sleep(0.01)


# 📀 seus caminhos
video_principal = r"C:\Users\SpeedrunsItsCool100\Desktop\Daphne-DVD\20260405_144327.mp4"
video_escape = r"C:\Users\SpeedrunsItsCool100\Desktop\Daphne-DVD\Escape.mp4"
video_death = r"C:\Users\SpeedrunsItsCool100\Desktop\Daphne-DVD\Death.mp4"

tempo_limite = 4.01

# ▶️ roda
resultado = play_video_timed(video_principal, tempo_limite)

# 🎬 resultado
if resultado == "ESCAPE":
    player = vlc.MediaPlayer(video_escape)
    player.play()
    time.sleep(10)

elif resultado == "DEATH":
    player = vlc.MediaPlayer(video_death)
    player.play()
    time.sleep(10)