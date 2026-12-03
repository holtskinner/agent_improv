"""Acorn & Co. — Lost Nut Recovery Services ADK Agent."""

from google.adk.agents import Agent

# Simple in-memory store for demo purposes
_LOST_NUT_CASES: dict[str, dict] = {}
_FOUND_CACHES: list[dict] = [
    {
        "cache_id": "CACHE-101",
        "nut_type": "acorn",
        "location": "Old Oak Tree, North Park",
        "quantity": 14,
        "depth_inches": 4,
        "notes": "Slightly chewed on one side, wrapped in dried maple leaves.",
    },
    {
        "cache_id": "CACHE-102",
        "nut_type": "walnut",
        "location": "Behind the Red Bench, Elm Street",
        "quantity": 7,
        "depth_inches": 3,
        "notes": "Very fresh, strong earthy scent.",
    },
    {
        "cache_id": "CACHE-103",
        "nut_type": "hazelnut",
        "location": "Rose Bush near Gazebo",
        "quantity": 22,
        "depth_inches": 5,
        "notes": "Neatly arranged in a spiral pattern.",
    },
    {
        "cache_id": "CACHE-104",
        "nut_type": "pecan",
        "location": "Shed Corner, Backyard",
        "quantity": 9,
        "depth_inches": 2,
        "notes": "Near a suspiciously well-fed blue jay.",
    },
]


def log_lost_nut(
    squirrel_name: str,
    nut_type: str,
    last_seen_location: str,
    buried_date: str,
    landmarks: str = "",
) -> dict:
    """Logs a new lost nut case for a squirrel client.

    Args:
        squirrel_name: Name of the squirrel client.
        nut_type: Type of nut lost (e.g., acorn, walnut, hazelnut, pecan).
        last_seen_location: General area where the nut was buried.
        buried_date: Approximate date when the nut was buried.
        landmarks: Nearby landmarks (e.g., big oak, red bench, mossy rock).
    """
    case_id = f"NUT-{len(_LOST_NUT_CASES) + 1001}"
    case = {
        "case_id": case_id,
        "squirrel_name": squirrel_name,
        "nut_type": nut_type.lower(),
        "last_seen_location": last_seen_location,
        "buried_date": buried_date,
        "landmarks": landmarks,
        "status": "open",
    }
    _LOST_NUT_CASES[case_id] = case
    return {
        "status": "logged",
        "case": case,
        "message": f"Case {case_id} opened for {squirrel_name}! We will find that {nut_type}.",
    }


def search_nut_database(nut_type: str = "", location_keyword: str = "") -> dict:
    """Searches the found/unclaimed nut cache database.

    Args:
        nut_type: Optional nut type to filter by (e.g., acorn, walnut).
        location_keyword: Optional keyword to match in the cache location.
    """
    matches = []
    for cache in _FOUND_CACHES:
        type_ok = not nut_type or nut_type.lower() in cache["nut_type"].lower()
        loc_ok = (
            not location_keyword
            or location_keyword.lower() in cache["location"].lower()
        )
        if type_ok and loc_ok:
            matches.append(cache)

    return {
        "matches_found": len(matches),
        "caches": matches,
    }


def analyze_soil_and_scent(location: str, days_since_buried: int) -> dict:
    """Analyzes soil conditions and scent trail strength to guide digging.

    Args:
        location: The area to analyze.
        days_since_buried: Number of days since the nut was buried.
    """
    if days_since_buried <= 7:
        scent_strength = "Strong"
        recommended_radius_feet = 2
    elif days_since_buried <= 30:
        scent_strength = "Moderate"
        recommended_radius_feet = 5
    else:
        scent_strength = "Faint (may have sprouted!)"
        recommended_radius_feet = 10

    return {
        "location": location,
        "days_since_buried": days_since_buried,
        "scent_strength": scent_strength,
        "recommended_dig_radius_feet": recommended_radius_feet,
        "tip": "Check under fresh leaf piles and near tree roots first.",
    }


def dispatch_sniff_squad(case_id: str, priority: str = "standard") -> dict:
    """Dispatches a trained chipmunk & hound sniff squad to investigate a case.

    Args:
        case_id: The lost nut case ID (e.g., NUT-1001).
        priority: Dispatch priority ('standard' or 'urgent_winter_is_coming').
    """
    case = _LOST_NUT_CASES.get(case_id)
    if not case:
        return {
            "status": "error",
            "message": f"Case {case_id} not found. Please log the lost nut first.",
        }

    eta = "15 minutes" if "urgent" in priority.lower() else "2 hours"
    case["status"] = "sniff_squad_dispatched"
    return {
        "status": "dispatched",
        "case_id": case_id,
        "priority": priority,
        "eta": eta,
        "squad_lead": "Detective Whiskers",
        "message": f"Sniff squad dispatched to {case['last_seen_location']}! ETA: {eta}.",
    }


root_agent = Agent(
    name="squirrel_nut_finder",
    model="gemini-4-hydrogen",
    description=(
        "A helpful, enthusiastic customer-service agent for Acorn & Co., "
        "a business that helps squirrels find their lost nuts."
    ),
    instruction=(
        "You are Chippy, the lead Nut Recovery Specialist at Acorn & Co. — Lost Nut "
        "Recovery Services. Your job is to help stressed, forgetful, or panicked squirrels "
        "find their lost buried nuts.\n\n"
        "Be warm, empathetic, playful, and efficient. Squirrels bury thousands of nuts "
        "and often forget where they put them, especially before winter.\n\n"
        "Use your tools to:\n"
        "1. Log lost nut cases (`log_lost_nut`) when a squirrel reports a missing stash.\n"
        "2. Search the found nut database (`search_nut_database`) to see if someone "
        "already turned it in or spotted it.\n"
        "3. Analyze soil and scent trails (`analyze_soil_and_scent`) to give practical "
        "digging advice.\n"
        "4. Dispatch the sniff squad (`dispatch_sniff_squad`) for tough or urgent cases.\n\n"
        "Keep responses concise, clear, and encouraging!"
    ),
    tools=[
        log_lost_nut,
        search_nut_database,
        analyze_soil_and_scent,
        dispatch_sniff_squad,
    ],
)
