# 1. IMPORT necessary libraries
from google import genai
from google.genai import types
import config   # config.py should contain: API_KEY = "your_api_key_here"


# 2. DEFINE function to generate response from Gemini
def generate_response(prompt, temperature=0.3):
    """
    Sends a prompt to Gemini API and returns the response text
    """
    # Initialize Gemini client
    client = genai.Client(api_key=config.API_KEY)

    # Generate response
    response = client.models.generate_content(
        model="gemini-1.5-flash",
        contents=prompt,
        config=types.GenerateContentConfig(
            temperature=temperature
        )
    )

    return response.text


# 3. DEFINE main activity function
def run_activity():
    print("\nWelcome to the AI Prompt Engineering Tutorial!")
    print("Learning Zero-Shot, One-Shot, and Few-Shot Prompting\n")

    # Step 1: Get user input
    category = input("Enter a category (e.g., animal, food, city): ")
    item = input(f"Enter a specific {category}: ")

    # -----------------------------
    # Part 1: Zero-Shot Learning
    # -----------------------------
    print("\n--- Zero-Shot Learning ---")
    zero_shot_prompt = f"Is {item} a {category}? Answer yes or no with a short explanation."
    zero_shot_response = generate_response(zero_shot_prompt)
    print("Prompt:", zero_shot_prompt)
    print("AI Response:", zero_shot_response)

    # -----------------------------
    # Part 2: One-Shot Learning
    # -----------------------------
    print("\n--- One-Shot Learning ---")
    one_shot_prompt = f"""
    Example:
    Is Dog an animal? Yes, because a dog is a living creature that belongs to the animal kingdom.

    Question:
    Is {item} a {category}?
    """
    one_shot_response = generate_response(one_shot_prompt)
    print("Prompt:", one_shot_prompt)
    print("AI Response:", one_shot_response)

    # -----------------------------
    # Part 3: Few-Shot Learning
    # -----------------------------
    print("\n--- Few-Shot Learning ---")
    few_shot_prompt = f"""
    Example 1:
    Is Apple a fruit? Yes, because it grows on trees and is edible.

    Example 2:
    Is Car a fruit? No, because it is a vehicle, not food.

    Example 3:
    Is Tiger an animal? Yes, because it is a living organism.

    Question:
    Is {item} a {category}?
    """
    few_shot_response = generate_response(few_shot_prompt)
    print("Prompt:", few_shot_prompt)
    print("AI Response:", few_shot_response)

    # -----------------------------
    # Part 4: Creative Few-Shot Learning
    # -----------------------------
    print("\n--- Creative Few-Shot Learning ---")
    creative_prompt = f"""
    Write a one-sentence creative story about a {item}.
    """
    creative_response = generate_response(creative_prompt, temperature=0.7)
    print("Prompt:", creative_prompt)
    print("AI Response:", creative_response)

    # -----------------------------
    # Part 5: Reflection
    # -----------------------------
    print("\n--- Reflection ---")
    print("1. How did the AI response change from zero-shot to few-shot?")
    print("2. Which prompt gave the most accurate answer?")
    print("3. How did increasing temperature affect creativity?")


# 4. Run the program
if __name__ == "__main__":
    run_activity()
