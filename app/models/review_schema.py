from pydantic import BaseModel


class ReviewComment(BaseModel):

    file: str = ""

    line: int

    category: str

    severity: str

    confidence: int

    comment: str