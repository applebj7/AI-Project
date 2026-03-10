import os
from groq import Groq

class AIService:
    def __init__(self):
        self.client = None

    def _get_client(self):
        api_key = os.getenv("GROQ_API_KEY")
        if api_key and api_key != "your_api_key_here":
            if not self.client or self.client.api_key != api_key:
                self.client = Groq(api_key=api_key)
            return self.client
        return None

    def get_explanation(self, expression, level):
        client = self._get_client()
        if not client:
            return {
                "result": "API Key 미설정",
                "concept": "환경 변수에 GROQ_API_KEY를 설정해 주세요.",
                "steps": ["Step 1: .env 파일에 키 입력", "Step 2: 서버 재시작"],
                "similar_problems": ["x + 1 = 2", "x - 5 = 10"]
            }

        # 수준별 가이드라인 정의
        level_guide = {
            "초등": "초등학생 눈높이에서 사탕, 사과 같은 구체적인 사물을 비유로 들어 설명해줘. 어려운 용어는 피하고 친절하게 알려줘.",
            "중등": "중등 교과 과정 용어를 사용해. 논리적인 계산 순서와 식의 변형 과정을 명확히 보여줘.",
            "고등": "고등수학 범주에서 설명해. 수능이나 내신에 자주 나오는 포인트나 실수를 줄이는 팁을 포함해줘. 수식은 반드시 LaTeX로 써.",
            "대학": "대학 수학 수준의 엄밀한 정의와 정리를 언급해. 대학원이나 전공 기초 수준의 깊이 있는 통찰을 포함해줘."
        }

        system_instruction = (
            "너는 최고의 수학/과학 교육 전문가야. 사용자의 질문에 대해 반드시 다음과 같은 JSON 형식으로만 응답해.\n"
            "형식: { \"result\": \"최종 결과\", \"concept\": \"핵심 개념 설명\", \"steps\": [\"1단계\", \"2단계\"...], \"similar_problems\": [\"문제1\", \"문제2\"] }\n"
            "중요: 모든 수학 수식은 반드시 $...$ 또는 $$...$$ 사이의 LaTeX 문법을 사용해."
        )

        prompt = f"학습 수준: {level}\n수식/질문: {expression}\n\n{level_guide.get(level, '')}\n이 질문에 대해 상세히 답변해줘."
        
        completion = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": system_instruction},
                {"role": "user", "content": prompt}
            ],
            response_format={"type": "json_object"}
        )
        
        import json
        return json.loads(completion.choices[0].message.content)
