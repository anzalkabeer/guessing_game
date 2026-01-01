from fastapi import FastAPI ,  HTTPException , Query
import random 
app = FastAPI()

@app.get("/", tags = ['homepage'])
def read_root():
    print ("Welcome to the GUESSING GAME " )
    return {'message' : 'the number will be between 1-100'}




@app.get("/guess/{number}", tags = ['guessing'])
def generate_number():
    generate_number = random.randint(1, 100)
    return generate_number



@app.get("/make_guess/", tags = ['make_guess'])
def make_guess(number: int = Query(..., description="Your guess"),):
    secret_number = generate_number()
    count = 0
    while number != secret_number:
        if number < 1 or number > 100:
            raise HTTPException(status_code=400, detail="Number must be between 1 and 100")

        if number < secret_number:
            return {"message": "Too low! Try again."}
            count+=1
        elif number > secret_number:
            return {"message": "Too high! Try again."}
            count+=1
        if count >= 10:
            return {"message": f"Sorry, you've used all your attempts. The correct number was {secret_number}."}
    return {"message": f"Congratulations! You guessed the correct number {secret_number}. and it took you {count} attempts."}