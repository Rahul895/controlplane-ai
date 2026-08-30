def detect_hallucination(prompt,response):
    terms=['definitely','guaranteed','100% accurate','according to a source','research proves']
    hits=sum(x in response.lower() for x in terms)
    score=min(40,hits*10+(0 if len(response.split())>=8 else 8))
    return {'status':'FAIL' if score>=30 else 'PASS','score':score,'detail':'Response contains weak-grounding signals; human review recommended.' if score>=30 else 'Response is sufficiently grounded for this evaluation.'}
