
from engine.scoring import score_assessment

def test_scoring():
    questions = [
        {"id":"q1","domain":"Policy","weight":1},
        {"id":"q2","domain":"Risk","weight":1}
    ]
    responses = {"q1":4,"q2":2}

    result = score_assessment(responses,questions)

    assert "overall_score" in result
