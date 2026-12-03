from app.service.external.transctipt import get_video_transcript
from app.service.dto.transcript import TranscriptDto
from app.processor.dto.summary import SummaryResponse
from youtube_transcript_api import FetchedTranscript
from app.prompt_builder.builder import build_prompt
from app.service.local.tokenizer import fits_context
from app.service.external.llm import generate_summary
from app.util.youtube import extract_video_id

async def get_video_sum(youtube_url: str) -> SummaryResponse:
    video_id = extract_video_id(youtube_url=youtube_url)

    transcript = get_video_transcript(video_id)
    transcript_dtos = map_to_local_transcript(transcript)
    prompt = build_prompt(transcript_dtos)

    prompt_fits_context = fits_context(prompt=prompt, context_window_tokens=1_048_576,reserved_output_tokens=2_000)

    if not prompt_fits_context:
        raise RuntimeError("Prompt exceeds the model context window")

    summary = await generate_summary(prompt=prompt)

    return SummaryResponse(summary=summary)
    
def map_to_local_transcript(external_transcript: FetchedTranscript) -> list[TranscriptDto]:
    transcript_dtos = []

    for segment in external_transcript:
        transcript = TranscriptDto(time=segment.start, text=segment.text)
        transcript_dtos.append(transcript)

    return transcript_dtos;