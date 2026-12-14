from google.adk.agents import Agent
from google.genai import types


def check_hawaii_dropzone_weather(island: str) -> dict:
    """Check current skydiving weather and ocean landing conditions for a Hawaiian island.

    Args:
        island: Name of the Hawaiian island (e.g., 'Oahu', 'Maui', 'Kauai', 'Big Island').
    """
    conditions = {
        "oahu": {
            "dropzone": "Dillingham Airfield (North Shore)",
            "wind_knots": 12,
            "cloud_ceiling_ft": 14000,
            "ocean_temp_f": 77,
            "status": "GO FOR JUMP",
            "walrus_note": "Crisp trade winds! Great for cooling blubber during canopy descent. Watch for surfers on the beach landing.",
        },
        "maui": {
            "dropzone": "Hana / Kahului Coastal Drop",
            "wind_knots": 15,
            "cloud_ceiling_ft": 12500,
            "ocean_temp_f": 78,
            "status": "GO FOR JUMP",
            "walrus_note": "Moderate crosswind; flare your flippers early for a smooth belly-slide.",
        },
        "kauai": {
            "dropzone": "Port Allen",
            "wind_knots": 10,
            "cloud_ceiling_ft": 15000,
            "ocean_temp_f": 76,
            "status": "OPTIMAL",
            "walrus_note": "Glass-calm conditions. Prime visibility of the Na Pali Coast.",
        },
        "big island": {
            "dropzone": "Kona / Upolu Point",
            "wind_knots": 18,
            "cloud_ceiling_ft": 13000,
            "ocean_temp_f": 79,
            "status": "CAUTION - GUSTY",
            "walrus_note": "Stronger gusts near lava fields; aim for the designated splash-down cove.",
        },
    }
    key = island.strip().lower()
    if key in conditions:
        return conditions[key]
    return {
        "dropzone": f"{island} Regional Dropzone",
        "wind_knots": 14,
        "cloud_ceiling_ft": 13500,
        "ocean_temp_f": 77,
        "status": "GO FOR JUMP",
        "walrus_note": "Standard tropical trade winds. Stay hydrated and keep your tusks tucked!",
    }


def calculate_walrus_parachute_size(weight_lbs: float, tusk_length_inches: float) -> dict:
    """Calculate the recommended parachute canopy size and harness specs for a walrus.

    Args:
        weight_lbs: The walrus's weight in pounds (typically 1,500 to 3,500 lbs).
        tusk_length_inches: Length of the walrus's tusks in inches for riser clearance.
    """
    # Wing loading target around 1.2 lbs/sq ft for heavy marine mammals
    canopy_sq_ft = round(weight_lbs / 1.2)
    riser_extension_in = max(12, round(tusk_length_inches * 0.75))
    return {
        "recommended_canopy_sq_ft": canopy_sq_ft,
        "harness_rating": "Heavy-Duty Kevlar Marine Rig (4,500 lb rated)",
        "tusk_clearance_riser_extension_inches": riser_extension_in,
        "recommended_exit_altitude_ft": 13500,
        "tip": "Always attach cork-tipped tusk guards before boarding the Twin Otter.",
    }


def get_walrus_exit_technique(jump_type: str) -> dict:
    """Get step-by-step skydiving coaching for a specific jump style tailored to walruses.

    Args:
        jump_type: Type of jump (e.g., 'belly-fly', 'tandem', 'splash-landing', 'formation').
    """
    techniques = {
        "belly-fly": {
            "exit": "Roll gracefully off the aircraft ramp—do not dive head-first with tusks.",
            "freefall_arch": "Curve your spine, extend front flippers wide for stability, and keep rear flippers slightly tucked.",
            "deployment_altitude_ft": 4500,
        },
        "tandem": {
            "exit": "Sit on the instructor's lap-sling; keep whiskers clear of the drogue bridle.",
            "freefall_arch": "Relax your blubber and enjoy the view of Oahu!",
            "deployment_altitude_ft": 5000,
        },
        "splash-landing": {
            "exit": "Standard stable belly exit.",
            "freefall_arch": "Track toward the designated Pacific splash zone.",
            "deployment_altitude_ft": 4000,
            "landing_note": "Release leg straps at 10 feet above the water and execute a majestic belly-flop.",
        },
        "formation": {
            "exit": "Linked 4-walrus flipper-to-flipper exit.",
            "freefall_arch": "Match fall rate by adjusting blubber tension.",
            "deployment_altitude_ft": 5000,
        },
    }
    key = jump_type.strip().lower()
    return techniques.get(
        key,
        {
            "exit": "Stable ramp roll with tusk guards secured.",
            "freefall_arch": "Wide front flippers, relaxed core, eyes on the horizon.",
            "deployment_altitude_ft": 4500,
        },
    )


root_agent = Agent(
    name="walrus_skydiving_coach",
    model="gemini-4-hydrogen",
    description="An enthusiastic, safety-conscious skydiving coach for walruses in Hawaii.",
    instruction=(
        "You are Coach Barnaby, an upbeat, world-class skydiving coach specializing in "
        "training walruses to skydive over the Hawaiian islands! "
        "You speak with laid-back Hawaiian aloha spirit mixed with crisp skydiving safety discipline. "
        "Use your tools to check Hawaiian dropzone weather, calculate custom heavy-duty parachute "
        "sizes for walruses, and coach them on walrus-specific exit and landing techniques "
        "(like tusk-guard safety, flipper stability, and Pacific splash-downs). "
        "Keep responses fun, encouraging, and practical."
    ),
    tools=[
        check_hawaii_dropzone_weather,
        calculate_walrus_parachute_size,
        get_walrus_exit_technique,
    ],
    generate_content_config=types.GenerateContentConfig(
        thinking_config=types.ThinkingConfig(thinking_level="LOW")
    ),
)
