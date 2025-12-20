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
        'download_archive': 'descargados.txt',
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        print(f"Descargando audios del canal: {url_canal}")
        ydl.download([url_canal])
        print("Descarga completada!")


if __name__ == '__main__':
    # Array de URLs a descargar
    urls = [
        "https://www.youtube.com/watch?v=3gEbLdQndps&list=PL0SN2nrZzKnHGsnz9w2LgeASmvqAhJEB6&index=1",
        "https://www.youtube.com/watch?v=KQamYf27nzI&list=PL0SN2nrZzKnHpcRGXqlHmyZiRkQvHR7X8",
        "https://www.youtube.com/watch?v=naw5FAG6P4U&list=PL0SN2nrZzKnFd2KlkcLaBFriASBmH1Q8u"
    ]

    # Descargar audios de cada URL
    for i, url in enumerate(urls, 1):
        print(f"\n{'='*60}")
        print(f"Procesando URL {i} de {len(urls)}")
        print(f"{'='*60}")
        descargar_audios_canal(url)
