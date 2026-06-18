from fastapi import FastAPI, APIRouter
from src.container import index_service
from src.scheme import UploadDocumentRequest, AskRequest, AskResponse
from src.container import ragService

router = APIRouter()

@router.post('/document')
def upload(request: UploadDocumentRequest):
    index_service.ingest_document(request.path)
    return {'status': '200'}

@router.post('/ask')
def ask(request: AskRequest):
    result = ragService.ask(request.question)

    return AskResponse(
        status='200',
        answer=result
    )
