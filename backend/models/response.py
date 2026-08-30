from pydantic import BaseModel
class Detection(BaseModel): name:str; status:str; score:int; detail:str
class Breakdown(BaseModel): name:str; value:int
class EvaluationResponse(BaseModel):
    decision:str; risk_score:int; risk_level:str; explanation:str; detections:list[Detection]; breakdown:list[Breakdown]
