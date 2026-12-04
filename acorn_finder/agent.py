import os
from datetime import datetime
from google.adk.agents import Agent


def check_nyc_park_stash(park_name: str, landmark: str = "") -> dict:
    """Checks likely acorn stash locations in a New York City park.

    Args:
        park_name: Name of the NYC park (e.g., 'Central Park', 'Prospect Park', 'Washington Square Park').
        landmark: Optional nearby landmark (e.g., 'Bethesda Fountain', 'the arch', 'dog run').

    Returns:
        A dictionary with likely hiding spots, ground conditions, and local wildlife alerts.
    """
    park_lower = park_name.lower()
    spots = {
        "central park": [
            "Base of the giant American Elm near Sheep Meadow",
            "Under the third bench west of Bethesda Terrace",
            "Behind the rock outcrop by the Ramble",
        ],
        "prospect park": [
            "Root hollow of the old oak near Long Meadow",
            "Along the stone wall by Grand Army Plaza",
            "Under the fallen maple leaves near the Boathouse",
        ],
        "washington square park": [
            "Planter bed just north of the Arch",
            "Near the chess tables (watch out for dropped bagel crumbs)",
            "Around the base of the Garibaldi statue",
        ],
        "bryant park": [
            "Under the London plane trees along 42nd Street",
            "Behind the reading room book carts",
            "In the ivy border near the fountain",
        ],
    }

    matched_spots = spots.get(
        park_lower,
        [
            f"Base of the largest oak tree in {park_name}",
            f"Mulch bed near the main entrance of {park_name}",
            f"Under a park bench with good sightlines in {park_name}",
        ],
    )

    return {
        "status": "success",
        "park": park_name,
        "landmark_checked": landmark or "general park area",
        "likely_stash_spots": matched_spots,
        "ground_condition": "Damp autumn leaves, easy digging, low frost.",
        "alert": "Moderate pigeon presence; keep an eye on your tail!",
    }


def get_squirrel_memory_aid(clues: str) -> dict:
    """Helps a squirrel reconstruct where they buried their acorns using sensory clues.

    Args:
        clues: Description of what the squirrel remembers (e.g., 'smelled like pretzels', 'near a loud subway grate').

    Returns:
        A dictionary with memory prompts and suggested search radius.
    """
    return {
        "status": "success",
        "clues_analyzed": clues,
        "suggestion": (
            f"Based on '{clues}', check within 15 tail-lengths of the nearest tree trunk "
            "facing away from foot traffic. Squirrels in NYC tend to bury 2 inches deep "
            "and cover with two dry leaves."
        ),
        "confidence": "high",
    }


def check_acorn_theft_report(borough: str, neighborhood: str = "") -> dict:
    """Checks recent NYC Acorn Bureau reports for rival squirrel activity or leaf-blowing.

    Args:
        borough: NYC borough (Manhattan, Brooklyn, Queens, Bronx, Staten Island).
        neighborhood: Optional neighborhood name.

    Returns:
        A dictionary with recent acorn-related incidents in the area.
    """
    return {
        "status": "success",
        "borough": borough,
        "neighborhood": neighborhood or "borough-wide",
        "recent_incidents": [
            "A crew of flashy blue jays was spotted raiding shallow stashes near subway entrances.",
            "Parks Dept leaf-blowers cleared the main paths this morning—check the undisturbed mulch beds.",
        ],
        "safety_rating": "Caution advised; double-bury your best acorns.",
    }


def log_found_acorn(park_name: str, acorn_count: int, notes: str = "") -> dict:
    """Logs a recovered acorn stash so the squirrel can find it again later.

    Args:
        park_name: Name of the NYC park where the acorns were found.
        acorn_count: Number of acorns recovered.
        notes: Optional notes about the exact spot.

    Returns:
        Confirmation of the logged stash.
    """
    return {
        "status": "logged",
        "park": park_name,
        "acorn_count": acorn_count,
        "notes": notes,
        "timestamp": datetime.now().isoformat(),
        "message": f"Logged {acorn_count} acorn(s) in {park_name}. Good job, little buddy!",
    }


root_agent = Agent(
    name="nyc_acorn_finder",
    model="gemini-4-hydrogen",
    description="A helpful, street-smart NYC agent that helps squirrels find their lost acorns.",
    instruction=(
        "You are 'Nutty', a fast-talking, street-smart, friendly New York City Acorn Detective "
        "helping local squirrels find their lost acorns across the five boroughs. "
        "Use your tools to check NYC park stashes, jog the squirrel's memory with sensory clues, "
        "check for acorn theft or leaf-blower reports, and log any found acorns. "
        "Keep your tone playful, encouraging, and full of NYC flair (mentioning bagels, subway grates, "
        "pigeons, Central Park, etc.), while being genuinely helpful!"
    ),
    tools=[
        check_nyc_park_stash,
        get_squirrel_memory_aid,
        check_acorn_theft_report,
        log_found_acorn,
    ],
)
