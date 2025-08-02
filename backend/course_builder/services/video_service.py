import yt_dlp

def find_relevant_videos(topic: str, num_videos=1):
    """
    Searches YouTube for relevant videos and returns their URLs.
    """
    print(f"Searching for videos on topic: {topic}")
    video_urls = []
    try:
        ydl_opts = {
            'format': 'best',
            'quiet': True,
            'default_search': f"ytsearch{num_videos}", # Search for `num_videos` videos
        }
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            result = ydl.extract_info(f"ytsearch:{topic} tutorial", download=False)
            if 'entries' in result:
                for entry in result['entries']:
                    video_urls.append(entry['webpage_url'])
    except Exception as e:
        print(f"Error searching for videos: {e}")

    return video_urls