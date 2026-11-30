from enum import Enum
from typing import TYPE_CHECKING

from Config import Zone, ZoneType

if TYPE_CHECKING:
    from pathfinder import Movement


class AnsiColor(Enum):
    """ANSI colour codes for terminal output."""
    BLACK = "30"
    RED = "31"
    GREEN = "32"
    YELLOW = "33"
    BLUE = "34"
    MAGENTA = "35"
    CYAN = "36"
    WHITE = "37"
    LIME = "92"
    ORANGE = "38;5;208"
    GOLD = "38;5;220"
    BROWN = "38;5;130"
    MAROON = "38;5;88"
    DARKRED = "38;5;124"
    CRIMSON = "38;5;160"
    PURPLE = "38;5;91"
    VIOLET = "38;5;213"


TYPES = {
    ZoneType.RESTRICTED: "[R]",
    ZoneType.BLOCKED: "[B]",
    ZoneType.PRIORITY: "[P]",
}
DRONE_COLOR = "cyan"


class Visualizer():
    """Builds the coloured text shown in the terminal."""

    def colorize(self, text: str, color: str | None) -> str:
        """Wrap text in a colour code. Plain text if the colour is unknown."""
        if color is None:
            return text
        try:
            code = AnsiColor[color.upper()].value
        except KeyError:
            return text
        return f"\033[{code}m{text}\033[0m"

    def label(self, zone: Zone, movement: "Movement") -> str:
        """Describe one zone: its tag, name and drone count."""
        tag = TYPES.get(zone.type, "")
        text = self.colorize(zone.name, zone.color)
        count = movement.zone_occupancy(zone)
        if zone is movement.config.start or zone is movement.config.end:
            parts = [tag, text, f"{count}"]
        else:
            parts = [tag, text, f"{count}/{zone.capacity}"]
        return " ".join(part for part in parts if part)

    def colorize_drones(self, drone_id: str) -> str:
        """Colour a drone's ID."""
        return self.colorize(drone_id, DRONE_COLOR)

    def turn_render(self, move_line: str) -> str:
        """Colour the drone IDs in one turn's move line."""
        moves = []
        for move in move_line.split():
            drone_id, _, destination = move.partition("-")
            moves.append(f"{self.colorize_drones(drone_id)}-{destination}")
        return " ".join(moves)

    def zone_states(self, movement: "Movement") -> str:
        """One line showing the state of every zone."""
        labels = [self.label(zone, movement) for zone in movement.config.zones]
        return "  |  ".join(labels)
