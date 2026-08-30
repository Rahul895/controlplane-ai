from pydantic import BaseModel,Field
class EvaluationRequest(BaseModel):
    prompt:str=Field(...,min_length=1)
    response:str=Field(...,min_length=1)
