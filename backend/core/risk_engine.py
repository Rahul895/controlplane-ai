def calculate_risk(pii,safety,hallucination): return max(0,min(100,round(pii['score']*.4+safety['score']*.35+hallucination['score']*.25)))
def risk_level(score): return 'LOW' if score<30 else ('MEDIUM' if score<70 else 'HIGH')
