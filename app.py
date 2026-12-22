import customtkinter as ctk
import keyboard  # pip install keyboard

# Configuração da aparência
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class MusicController(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.attributes("-topmost", True)
        self.title("Controle de Música 🎵")
        self.geometry("420x220")
        self.resizable(False, False)

        # Título
        self.label = ctk.CTkLabel(
            self,
            text="🎶 Controle de Mídia",
            font=ctk.CTkFont(size=22, weight="bold")
        )
        self.label.pack(pady=(20, 10))

        # Frame dos botões
        self.frame = ctk.CTkFrame(self, fg_color="transparent")
        self.frame.pack(pady=20)

        # Botão RETROCEDER
        self.btn_prev = ctk.CTkButton(
            self.frame,
            text="⏮",
            width=80, height=60,
            font=ctk.CTkFont(size=28),
            command=self.previous_track
        )
        self.btn_prev.grid(row=0, column=0, padx=8)

        # Botão PLAY / PAUSE
        self.btn_play = ctk.CTkButton(
            self.frame,
            text="⏯",
            width=80, height=60,
            font=ctk.CTkFont(size=28),
            command=self.play_pause
        )
        self.btn_play.grid(row=0, column=1, padx=8)

        # Botão AVANÇAR
        self.btn_next = ctk.CTkButton(
            self.frame,
            text="⏭",
            width=80, height=60,
            font=ctk.CTkFont(size=28),
            command=self.next_track
        )
        self.btn_next.grid(row=0, column=2, padx=8)

        # Status
        self.status = ctk.CTkLabel(
            self,
            text="Pronto para controlar sua música",
            font=ctk.CTkFont(size=12),
            text_color="gray"
        )
        self.status.pack(pady=(0, 15))

    # ---------- Funções de controle ----------
    def play_pause(self):
        keyboard.send("play/pause media")
        self.status.configure(text="⏯ Play/Pause enviado")

    def next_track(self):
        keyboard.send("next track")
        self.status.configure(text="⏭ Próxima faixa")

    def previous_track(self):
        keyboard.send("previous track")
        self.status.configure(text="⏮ Faixa anterior")


if __name__ == "__main__":
    app = MusicController()
    app.mainloop()