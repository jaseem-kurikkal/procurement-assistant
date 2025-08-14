from nlp_parser import parse_query
from db_queries import ProcurementAssistant

def chat_interface():
    """
    Initializes the procurement assistant and starts the main chat loop.
    """
    assistant = ProcurementAssistant()
    print("Procurement Assistant: Hello! I can answer questions about California's procurement data. Type 'quit' to exit.")

    while True:
        user_input = input("You: ")
        if user_input.lower() == 'quit':
            print("Procurement Assistant: Goodbye!")
            assistant.close()
            break

        parsed_query = parse_query(user_input)
        intent = parsed_query['intent']
        entities = parsed_query['entities']
        response = "Sorry, I couldn't understand that query. Can you please rephrase?"

        try:
            if intent == "get_total_spending":
                total = assistant.get_total_spending(
                    month=entities.get('month'),
                    year=entities.get('year')
                )
                if total > 0:
                    response = f"The total spending for the specified period was ${total:,.2f}."
                else:
                    response = "No spending data found for that period."

            elif intent == "get_highest_spending_quarter":
                quarter = assistant.get_highest_spending_quarter(year=entities.get('year'))
                response = f"The quarter with the highest spending was {quarter}."

            elif intent == "get_frequently_ordered_items":
                items = assistant.get_frequently_ordered_items()
                if items:
                    response = "The most frequently ordered items are:\n" + "\n".join([f"- {item}" for item in items])
                else:
                    response = "No frequently ordered items could be determined."

        except Exception as e:
            response = f"An error occurred while processing your request: {e}"

        print(f"Procurement Assistant: {response}")

if __name__ == "__main__":
    chat_interface()