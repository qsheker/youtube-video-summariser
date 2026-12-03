from dataclasses import dataclass

@dataclass
class SummaryResponse:
    summary: str

@dataclass
class SummaryRequest:
    youtube_url: str    