
def get_follow_up_questions(request_title):
    
    title = request_title.lower()

    if "plumber" in title:
        return ["Is it urgent?", "Where is the exact location?"]

    elif "electrician" in title:
        return ["What appliance needs repair?", "When do you need it?"]

    elif "crash barrier installation machine" in title:
        return [
            "What is your budget range for the machine?",
            "Do you prefer a new or second-hand machine?"
        ]

    elif "rock breaker" in title:
        return [
            "What is the required capacity/size of the rock breaker?",
            "Are you looking for a new or used machine?"
        ]

    else:
        return ["Can you provide more details?", "When should the vendor contact you?"]
