from openai import AsyncOpenAI

#from app.config import OPENAI_API_KEY, MODEL_NAME
from app.settings import settings

from app.exceptions import ChatbotException

client = AsyncOpenAI(api_key=settings.openai_api_key)

class ChatService:

    @staticmethod
    async def get_response(user_message: str) -> str:
        
        try:

            response = await client.chat.completions.create(
                model=settings.model_name,
                messages=[
                    {
                        "role": "system",
                        "content": "You are a helpful assistant."
                    },
                    {
                        "role": "user",
                        "content": user_message
                    }
                ],
                temperature=0.3
            )

            return response.choices[0].message.content
    
        except Exception as ex:
    
            raise ChatbotException(
                f"OpenAI call failed : {str(ex)}"
            )