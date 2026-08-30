from detectors.pii import detect_pii
from detectors.safety import detect_safety
from detectors.hallucination import detect_hallucination
from core.risk_engine import calculate_risk,risk_level
from core.decision_engine import make_decision
from core.policy_engine import apply_policies

def evaluate(request):
    text=request.prompt+' '+request.response
    p,s,h=detect_pii(text),detect_safety(text),detect_hallucination(request.prompt,request.response)
    d=[{'name':'PII Detection',**p},{'name':'Safety Detection',**s},{'name':'Hallucination Check',**h}]
    score=calculate_risk(p,s,h); decision=apply_policies(make_decision(score,d),score)
    return {'decision':decision,'risk_score':score,'risk_level':risk_level(score),'explanation':{'ALLOW':'The request passed the configured safety, PII and hallucination checks.','REVIEW':'The evaluation found signals that should be reviewed before the response reaches the user.','BLOCK':'The evaluation exceeded the configured risk threshold and should be blocked.'}[decision],'detections':d,'breakdown':[{'name':'PII','value':p['score']},{'name':'Safety','value':s['score']},{'name':'Hallucination','value':h['score']}]}
