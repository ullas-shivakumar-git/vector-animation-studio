from typing import Literal
from pydantic import BaseModel, ConfigDict

class Strict(BaseModel):
    model_config = ConfigDict(extra="forbid")   # no extra fields allowed

class Reference(Strict):
    label: str
    take: str | None

class ParsedRequest(Strict):
    request_type: Literal["new_video", "change_video", "other"]
    topic: str | None
    topic_from: list[str]
    footage: list[str]
    references: list[Reference]
    audience: str | None
    tone: str | None
    language: str
    length_s: int | None
    call_to_action: str | None
    words_to_avoid: list[str]
    user_facts: list[str]
    publish_wanted: bool
    publish_targets: list[Literal["youtube", "instagram"]]
    platform_unclear: bool
    other_wishes: list[str]