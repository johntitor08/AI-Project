import difflib
import json

def upload_db():
    with open('C:\\Users\\johnt\\Desktop\\Programming\\Project\\Python\\AI-Project\\database.json', 'r') as file:
        return json.load(file)
    
def write_to_db(data):
    with open('C:\\Users\\johnt\\Desktop\\Programming\\Project\\Python\\AI-Project\\database.json', 'w') as file:
        json.dump(data, file, indent=2)

def find_closest_match(user_input, data):
    questions = [item['question'] for item in data]
    closest_matches = difflib.get_close_matches(user_input, questions, n=1, cutoff=0.6)
    
    if closest_matches:
        for item in data:
            if item['question'] == closest_matches[0]:
                return item['answer']
    else:
        print("ChatBot: I don't have an answer for that. Could you please provide the correct answer?")
        correct_answer = input("You: ")
        new_entry = {'question': user_input, 'answer': correct_answer}
        data.append(new_entry)
        write_to_db(data)
        print("Chatbot: Thank you! I've learned something new.")
        return correct_answer

def find_answer(user_input):
    data = upload_db()
    return find_closest_match(user_input, data)

def chat_bot():
    print("ChatBot: Hello! Ask me anything. Type 'exit' or 'quit' to end the chat.")

    while True:
        user_input = input("You: ")

        if user_input.lower() in ['exit', 'quit']:
            print("ChatBot: Goodbye!")
            break

        answer = find_answer(user_input)
        print(f"ChatBot: {answer}")

if __name__ == "__main__":
    chat_bot()
