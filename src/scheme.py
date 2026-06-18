from pydantic import BaseModel


class UploadDocumentRequest(BaseModel):
    path: list[str]



class AskRequest(BaseModel):
    question: str


class AskResponse(BaseModel):
    status: str
    answer: str