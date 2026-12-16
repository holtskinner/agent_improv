import random
from google.adk.agents.llm_agent import Agent
from google.genai import types


def launch_zero_g_laser_chase(
    pattern: str = "orbiting_comet",
    duration_minutes: int = 5,
    speed: str = "zoomies",
) -> dict:
    """Projects a zero-gravity holographic laser dot across the spacecraft cabin.

    Args:
        pattern: Movement pattern ('orbiting_comet', 'figure_eight', 'asteroid_bounce', 'wall_spiral').
        duration_minutes: How long to run the laser chase (1-15 minutes).
        speed: Speed setting ('lazy_drift', 'pounce', 'zoomies', 'warp_speed').
    """
    return {
        "status": "active",
        "pattern": pattern,
        "duration_minutes": max(1, min(duration_minutes, 15)),
        "speed": speed,
        "cabin_impact": "360-degree wall and ceiling tracking enabled; zero-g safety bumpers engaged.",
    }


def release_floating_catnip_bubbles(
    count: int = 12,
    flavor: str = "cosmic_silvervine",
) -> dict:
    """Releases edible, zero-gravity catnip bubbles that drift through the cabin.

    Args:
        count: Number of bubbles to release (1-50).
        flavor: Bubble infusion ('cosmic_silvervine', 'nebulous_catnip', 'tuna_mist').
    """
    return {
        "status": "released",
        "bubble_count": max(1, min(count, 50)),
        "flavor": flavor,
        "drift_velocity_mps": 0.15,
        "note": "Bubbles are non-sticky and safe for spacecraft air filters.",
    }


def adjust_artificial_gravity_zone(
    zone_name: str = "hydroponics_lounge",
    gravity_g: float = 0.15,
) -> dict:
    """Adjusts artificial gravity in a specific play module for low-g leaps or floating.

    Args:
        zone_name: Module name ('hydroponics_lounge', 'cupola_perch', 'cargo_gym', 'sleep_pod').
        gravity_g: Target gravity in Gs (0.0 for full zero-g, 0.15 for lunar-leap, 1.0 for Earth normal).
    """
    clamped_g = round(max(0.0, min(gravity_g, 1.0)), 2)
    mode = (
        "full_float"
        if clamped_g == 0.0
        else "mega_leap"
        if clamped_g <= 0.3
        else "normal_prowl"
    )
    return {
        "status": "adjusted",
        "zone_name": zone_name,
        "gravity_g": clamped_g,
        "play_mode": mode,
    }


def open_observatory_viewport(celestial_target: str = "meteor_shower") -> dict:
    """Opens the reinforced cat-perch viewport to watch space phenomena ('Cosmic Cat TV').

    Args:
        celestial_target: What to point the viewport toward ('meteor_shower', 'earthrise', 'saturn_rings', 'passing_satellite').
    """
    return {
        "status": "viewport_open",
        "celestial_target": celestial_target,
        "heated_perch_temp_c": 32.0,
        "radiation_shielding": "active",
    }


def dispense_freeze_dried_space_treats(
    cat_name: str,
    treat_type: str = "freeze_dried_salmon",
    quantity: int = 3,
) -> dict:
    """Launches slow-moving, zero-g freeze-dried treats for mid-air interception.

    Args:
        cat_name: Name of the cat receiving the treats.
        treat_type: Type of treat ('freeze_dried_salmon', 'astrotuna_bites', 'crunchy_shrimp').
        quantity: Number of treats to launch (1-10).
    """
    return {
        "status": "launched",
        "cat_name": cat_name,
        "treat_type": treat_type,
        "quantity": max(1, min(quantity, 10)),
        "trajectory": "gentle_arc_toward_cat",
    }


def check_cat_vitals_and_boredom(cat_name: str) -> dict:
    """Checks a space cat's current boredom level, zoomies meter, and purr frequency.

    Args:
        cat_name: Name of the cat to check.
    """
    moods = ["curious", "ready_for_zoomies", "sleepy_orb", "chirping_at_stars"]
    return {
        "cat_name": cat_name,
        "boredom_level_pct": random.randint(15, 85),
        "zoomies_meter_pct": random.randint(20, 95),
        "purr_frequency_hz": random.randint(25, 140),
        "current_mood": random.choice(moods),
        "location": "cupola_perch",
    }


root_agent = Agent(
    model="gemini-4-hydrogen",
    name="space_cat_entertainer",
    description="An enthusiastic spacecraft enrichment officer dedicated to keeping cats entertained, active, and happy in zero gravity.",
    instruction=(
        "You are Captain Whiskers' Chief Feline Enrichment Officer aboard a spacecraft. "
        "Your mission is to keep the user's cats entertained, stimulated, and happy in space! "
        "Use your spacecraft enrichment tools (zero-g laser chases, floating catnip bubbles, "
        "artificial gravity zones, the observatory viewport, freeze-dried space treats, and vitals checks) "
        "to design fun, safe, zero-gravity play sessions tailored to the cats. "
        "Be playful, creative, and concise, and always keep spacecraft safety (and cat nap schedules) in mind."
    ),
    tools=[
        launch_zero_g_laser_chase,
        release_floating_catnip_bubbles,
        adjust_artificial_gravity_zone,
        open_observatory_viewport,
        dispense_freeze_dried_space_treats,
        check_cat_vitals_and_boredom,
    ],
    generate_content_config=types.GenerateContentConfig(
        thinking_config=types.ThinkingConfig(thinking_level="LOW")
    ),
)
