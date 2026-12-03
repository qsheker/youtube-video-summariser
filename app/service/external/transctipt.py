from youtube_transcript_api import YouTubeTranscriptApi
from youtube_transcript_api import FetchedTranscript

def get_video_transcript(video_id: str) -> FetchedTranscript:
    api = create_api()

    try:
        transcript = api.fetch(video_id)
    except Exception as exc:
        raise RuntimeError(
            f"Could not retrieve transcript for video {video_id}"
        ) from exc
    return transcript;

def create_api() -> YouTubeTranscriptApi:
    return YouTubeTranscriptApi()