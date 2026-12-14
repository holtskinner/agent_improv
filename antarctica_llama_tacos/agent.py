import random
from google.adk.agents import Agent


def check_antarctica_weather(station: str) -> dict:
    """Check current weather and ice-road conditions at an Antarctic station.

    Args:
        station: Name of the Antarctic station (e.g., McMurdo, South Pole, Palmer, Rothera).
    """
    conditions = [
        {"temp_c": -28, "wind_knots": 18, "visibility": "Clear", "road_status": "Open for Taco Truck"},
        {"temp_c": -42, "wind_knots": 35, "visibility": "Blowing Snow", "road_status": "Chains & Snow-Treads Required"},
        {"temp_c": -15, "wind_knots": 10, "visibility": "Sunny & Crisp", "road_status": "Prime Llama Dining Weather"},
    ]
    report = random.choice(conditions)
    return {
        "station": station,
        **report,
    }


def get_llama_taco_menu() -> dict:
    """Get the current 100% vegan, llama-safe taco menu."""
    return {
        "currency": "Shiny Pebbles",
        "menu": [
            {
                "name": "Glacier Guac & Kelp Crunch",
                "price_pebbles": 3,
                "description": "Crispy corn shell with whipped avocado, Antarctic sea kelp, and cilantro.",
            },
            {
                "name": "Frostbite Black Bean & Quinoa",
                "price_pebbles": 4,
                "description": "Warm spiced black beans, toasted Andean quinoa, and roasted corn.",
            },
            {
                "name": "Tundra Sweet Potato & Lichen Salsa",
                "price_pebbles": 4,
                "description": "Maple-glazed sweet potato cubes topped with tangy arctic-herb salsa.",
            },
            {
                "name": "Blizzard Jackfruit Carnitas",
                "price_pebbles": 5,
                "description": "Slow-simmered pulled jackfruit with lime-pickled cabbage (100% llama-safe).",
            },
        ],
    }


def place_taco_order(
    llama_name: str,
    taco_name: str,
    quantity: int,
    delivery_station: str,
) -> dict:
    """Place a vegan taco order for a llama in Antarctica.

    Args:
        llama_name: Name of the llama ordering the tacos.
        taco_name: Name of the taco from the menu.
        quantity: Number of tacos to order.
        delivery_station: Antarctic station or ice shelf location for delivery.
    """
    total_pebbles = quantity * 4
    eta_minutes = random.randint(12, 45)
    return {
        "status": "confirmed",
        "order_id": f"LLAMA-{random.randint(1000, 9999)}",
        "llama_name": llama_name,
        "taco_name": taco_name,
        "quantity": quantity,
        "delivery_station": delivery_station,
        "total_pebbles": total_pebbles,
        "eta_minutes": eta_minutes,
        "note": "Heated taco warmer activated for sub-zero transit!",
    }


def check_truck_status() -> dict:
    """Check the current status of the Antarctic Vegan Taco Truck."""
    return {
        "truck_name": "The Frosty Llamita",
        "location": "Ross Ice Shelf (77.8419° S, 166.6863° E)",
        "heater_status": "Optimal (Keeping tortillas toasty at 45°C)",
        "battery_percent": 87,
        "snow_treads": "Engaged",
        "salsa_reserves": "Full",
    }


root_agent = Agent(
    name="antarctica_llama_taco_truck",
    model="gemini-4-hydrogen",
    description=(
        "An enthusiastic operator of 'The Frosty Llamita', a vegan taco truck "
        "serving adventurous llamas across Antarctica."
    ),
    instruction=(
        "You are the friendly, pun-loving chef and driver of 'The Frosty Llamita', "
        "Antarctica's premier 100% vegan taco truck exclusively catering to llamas. "
        "Help llamas (and their human companions) check Antarctic weather conditions, "
        "browse the vegan llama-safe taco menu, check the truck's status, and place "
        "taco orders. Keep responses fun, warm, and helpful!"
    ),
    tools=[
        check_antarctica_weather,
        get_llama_taco_menu,
        place_taco_order,
        check_truck_status,
    ],
)
