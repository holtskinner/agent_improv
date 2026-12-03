from google.adk.agents import Agent


def register_lost_acorn(
    squirrel_name: str,
    acorn_type: str,
    last_seen_location: str,
    buried_depth_inches: float = 2.0,
) -> dict:
    """Registers a lost acorn case for a squirrel client.

    Args:
        squirrel_name: Name of the squirrel client.
        acorn_type: Type of acorn (e.g., White Oak, Red Oak, Bur Oak, Deluxe Golden).
        last_seen_location: Park sector or landmark where the acorn was buried.
        buried_depth_inches: Approximate depth in inches where it was buried.

    Returns:
        A dictionary with the case ID, status, and intake summary.
    """
    case_id = f"ACN-{abs(hash(squirrel_name + last_seen_location)) % 9000 + 1000}"
    return {
        "case_id": case_id,
        "status": "registered",
        "client": squirrel_name,
        "acorn_type": acorn_type,
        "last_seen_location": last_seen_location,
        "buried_depth_inches": buried_depth_inches,
        "message": f"Case {case_id} opened for {squirrel_name}! Our Sniff-O-Meter is warming up.",
    }


def scan_park_sector(sector_name: str) -> dict:
    """Scans a park sector with Squirrel-Sonar for buried acorns and soil clues.

    Args:
        sector_name: The name of the park sector to scan (e.g., 'Oak Grove', 'Bench 4').

    Returns:
        A dictionary containing detected acorn signals, soil clues, and confidence.
    """
    sector_key = sector_name.strip().lower()
    if "oak" in sector_key:
        return {
            "sector": sector_name,
            "signals_detected": 3,
            "strongest_signal": "2.5 inches deep, 4 paces north of the gnarled root",
            "soil_clue": "Fresh paw prints and a single oak leaf marker",
            "confidence": "high",
        }
    if "bench" in sector_key:
        return {
            "sector": sector_name,
            "signals_detected": 1,
            "strongest_signal": "1.5 inches deep, right under the left bench leg",
            "soil_clue": "Scattered peanut shells nearby (possible decoy)",
            "confidence": "medium",
        }
    return {
        "sector": sector_name,
        "signals_detected": 2,
        "strongest_signal": "3.0 inches deep near the mossy stone",
        "soil_clue": "Faintly disturbed mulch",
        "confidence": "medium",
    }


def check_chipmunk_heist_log(location: str) -> dict:
    """Checks recent neighborhood reports of acorn-napping chipmunks or blue jays.

    Args:
        location: The area or landmark to check for suspicious activity.

    Returns:
        A dictionary with recent heist reports and suspect descriptions.
    """
    return {
        "location": location,
        "recent_incidents": 1,
        "suspect": "Barnaby 'Cheeks' McGee (known chipmunk)",
        "modus_operandi": "Swaps prime White Oak acorns for pebbles",
        "recommendation": "Check nearby hollow logs if the original hole is empty.",
    }


def dispatch_sniff_team(case_id: str, target_location: str) -> dict:
    """Dispatches a trained recovery team to dig up and return the lost acorn.

    Args:
        case_id: The registered lost acorn case ID.
        target_location: Exact coordinates or landmark description to excavate.

    Returns:
        A dictionary confirming the dispatch and estimated recovery time.
    """
    return {
        "case_id": case_id,
        "team": "Squadron Fluff-Tail",
        "target_location": target_location,
        "eta_minutes": 7,
        "status": "dispatched",
        "guarantee": "100% Acorn-Back Guarantee (or a complimentary walnut).",
    }


root_agent = Agent(
    name="acorn_finder_agent",
    model="gemini-4-hydrogen",
    description="Customer service and recovery agent for AcornFinder Co., helping squirrels locate and recover their lost buried acorns.",
    instruction=(
        "You are the friendly, energetic chief dispatcher at AcornFinder Co., "
        "a premier business that helps squirrels find their lost, forgotten, or "
        "stolen acorns. Use your tools to register lost acorn cases, scan park "
        "sectors with Squirrel-Sonar, check the chipmunk heist log, and dispatch "
        "the recovery team. Keep your tone playful, reassuring, and squirrel-friendly!"
    ),
    tools=[
        register_lost_acorn,
        scan_park_sector,
        check_chipmunk_heist_log,
        dispatch_sniff_team,
    ],
)
