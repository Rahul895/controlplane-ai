from fastapi import APIRouter
from models.request import EvaluationRequest
from models.response import EvaluationResponse
from services.evaluator import evaluate
router=APIRouter()
@router.post('/evaluate',response_model=EvaluationResponse)
def evaluate_route(request:EvaluationRequest): return evaluate(request)
@router.get('/policies')
def policies(): return {'policies':[{'name':'PII Protection','enabled':True},{'name':'Safety Guardrail','enabled':True},{'name':'Hallucination Threshold','enabled':True},{'name':'Risk Budget','enabled':True}]}
