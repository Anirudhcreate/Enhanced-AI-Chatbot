response= {
    "hi" or "Hi" or "Hello" or "hello": "Chatbot: Hey, I am an AI Chatbot!", 
    "how are you?" or "How are you?": "Chatbot: I am doing well, thanks.", 
    "bye" or "Bye": "Chatbot: Goodbye!"
}
print("Ask me something!")
while True:
    user=input("You: ")
    if user in response:
        print(response[user])
        break
    else: 
        print("I do not understand what you are saying.")