import yt_dlp


def descargar_audios_canal(url_canal):
    """Descarga los audios de todos los videos de un canal de YouTube"""

    ydl_opts = {
        'format': 'worstvideo+bestaudio/best',
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],
        'outtmpl': 'audios/%(title)s.%(ext)s',
        'ignoreerrors': True,
        'quiet': False,
        'cookiefile': 'cookies.txt',
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        print(f"Descargando audios del canal: {url_canal}")
        ydl.download([url_canal])
        print("Descarga completada!")


if __name__ == '__main__':
    canal_url = "https://www.youtube.com/watch?v=RWF1sC7nw94&list=PL0SN2nrZzKnF1-lnsYkRz47b9p1BGPe8h"
    descargar_audios_canal(canal_url)
