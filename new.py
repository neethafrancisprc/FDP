from google import genai
 
client = genai.Client(api_key="AIzaSyBL9Ho_nEqEeeJnORMbVRhgWa1g4kD-nCQ")
 
response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="Explain MERN in simple terms"
)
 
print(response. Text)