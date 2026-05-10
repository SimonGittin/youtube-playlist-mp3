from downloader import download_playlist


def main():
    print("YouTube Playlist MP3 Downloader\n")

    playlist_url = input("Enter playlist URL: ").strip()

    if not playlist_url:
        print("No URL provided.")
        return

    try:
        download_playlist(playlist_url)
        print("All available downloads completed.")

    except Exception as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()