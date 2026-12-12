
def handle_greeting(data):
    name = str(data.get("name", "World")).strip()
    style = data.get("style", "Creative")

    if not name:
        name = "World"

    greetings = {
        "Creative": f"✨ Hello, {name}! You're amazing. Keep shining and creating wonderful things!",
        "Funny": f"😂 Hey {name}! The world is lucky to have you!",
        "Professional": f"💼 Welcome, {name}! Wishing you success and new opportunities.",
        "Motivational": f"🔥 {name}, believe in yourself. Your journey to greatness starts today!"
    }

    return {
        "success": True,
        "name": name,
        "style": style,
        "message": greetings.get(style, greetings["Creative"])
    }
