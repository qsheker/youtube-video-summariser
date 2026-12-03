from app.service.dto.transcript import TranscriptDto


SYSTEM_PROMPT_TEMPLATE = """
Составь краткую суммаризацию видео по транскрипту ниже.
Для каждого пункта укажи таймкод исходного сегмента.
Не добавляй факты, которых нет в транскрипте.

Транскрипт:
{transcript}
"""

def build_prompt(transcript_dtos: list[TranscriptDto]) -> str:
    transcript_text = "\n".join(f"[{dto.time}] {dto.text}" for dto in transcript_dtos)
    return SYSTEM_PROMPT_TEMPLATE.format(transcript=transcript_text)