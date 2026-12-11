import os
import json
from google import genai
from pydantic import BaseModel, Field, ValidationError


# =====================================
# 1. TRAVEL PLAN DATA SCHEMA
# =====================================

class TravelPlan(BaseModel):
    destination: str
    days: int = Field(gt=0, le=30)
    places: list[str]
    estimated_budget: float = Field(gt=0)
    travel_tips: list[str]


# =====================================
# 2. GEMINI API CONNECTION
# =====================================

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found. Check your environment variable.")

client = genai.Client(api_key=api_key)

print("Gemini API connection setup successful!")


# =====================================
# 3. GENERATE TRAVEL PLAN USING AI
# =====================================

def generate_travel_plan(destination, days):

    interaction = client.interactions.create(
        model="gemini-3.5-flash-lite",
        input=f"""
        Create a travel plan for {destination} for {days} days.

        Include:
        - Destination
        - Number of days
        - Places to visit
        - Estimated budget in Indian Rupees
        - Useful travel tips

        Return data matching the given JSON schema.
        """,
        response_format=TravelPlan.model_json_schema(),
        store=False
    )

    return interaction.output_text


# =====================================
# 4. VALIDATE AI OUTPUT
# =====================================

def validate_travel_plan(json_text):

    data = json.loads(json_text)

    plan = TravelPlan.model_validate(data)

    return plan


# =====================================
# 5. RETRY AND REPAIR SYSTEM
# =====================================

def generate_with_retry(destination, days, max_retries=2):

    for attempt in range(max_retries + 1):

        try:
            print("\nGenerating travel plan...")

            ai_output = generate_travel_plan(destination, days)

            plan = validate_travel_plan(ai_output)

            print("Valid data received!")
            return plan

        except (ValidationError, json.JSONDecodeError) as error:

            print("Validation failed!")
            print("Attempt:", attempt + 1)
            print("Error:", error)

            if attempt == max_retries:
                raise ValueError("Unable to generate valid travel data.")

            print("Retrying with corrected instructions...")


# =====================================
# 6. MAIN PROGRAM
# =====================================

print("\n================================")
print(" AI TRAVEL PLANNER")
print("================================")

destination = input("Enter destination: ")
days = int(input("Enter number of days: "))

try:

    final_plan = generate_with_retry(destination, days)

    print("\n===== FINAL VALIDATED TRAVEL PLAN =====")

    print(final_plan.model_dump_json(indent=4))

    print("\nPROJECT COMPLETED SUCCESSFULLY!")

except Exception as error:

    print("\nProject error:", error)


# =====================================
# 7. TEST INVALID DATA REJECTION
# =====================================

print("\n===== INVALID DATA TEST =====")

bad_data = {
    "destination": "Goa",
    "days": -5,
    "places": ["Baga Beach"],
    "estimated_budget": 10000,
    "travel_tips": ["Carry sunscreen"]
}

try:

    TravelPlan.model_validate(bad_data)

    print("Unexpected: Invalid data was accepted.")

except ValidationError:

    print("Invalid data rejected successfully!")
