from dataclasses import dataclass

@dataclass
class TranscriptDto:
    time: float
    text: str
    
def to_transcript_dto() -> TranscriptDto:
    return TranscriptDto(   
        time=segment.start,
        text=segment.text,
    )