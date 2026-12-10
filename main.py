from fastapi import FastAPI #import packages
from pydantic import BaseModel, Field

app = FastAPI() #We have created the application object.


class ChatRequest(BaseModel):
    question: str
    
    # a valid question from our users would be in strings "What is a decorated" 

class SummariseRequest(BaseModel):
    text: str
    
class QuizRequest(BaseModel):
    topic: str = Field(min_length=5, max_length=100)
    number_of_questions: int = Field(default=5, ge=1, le=20)


@app.get("/")

# def home():
#     return {
#      "Message": "Welcome to Mr E's AI Learning Arena!"}
    
# we added our health endpoint
@app.get("/health")

def health_check():
    return{
        "status": "ok",
        "message": "Backend is running successfully"
    }

# we added our chat endpoint
    
@app.post("/chat")
def chat(request: ChatRequest):
    return{
        "question": request.question,
        "answer": f"You asked: {request.question}"
        
    }
    
# add the quiz section endpoint

@app.post("/quiz")

def generate_quiz(request: QuizRequest):
    question = [
        
        f"Question {number}: Explain the concept of {request.topic}."
        for number in range(1, request.number_of_questions + 1)    
    ]
    
    return {
        "topic": request.topic,
        "questions": question
    }
    
    
@app.post("/summarise")

def summarise(request: SummariseRequest):
    words = request.text.split()
    
    summary = " ".join(words[:20])
    
    return {
        "original_word": len(words),
        "summary": summary
    }
