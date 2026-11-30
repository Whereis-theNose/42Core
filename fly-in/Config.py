from dataclasses import dataclass
from enum import Enum
from typing import Any


class Color(str, Enum):
    """Colour names. Not used yet."""
    RED = "red"
    BLUE = "blue"


class ZoneType(str, Enum):
    """The four zone types a map can use."""
    NORMAL = "normal"
    BLOCKED = "blocked"
    RESTRICTED = "restricted"
    PRIORITY = "priority"


class MapParser():
    """Reads and checks a map file, one line at a time."""

    @staticmethod
    def parse_metadata(
        metadata_str: str, line_number: int
    ) -> dict[str, str | int]:
        """Parse metadata like 'color=green max_drones=2' into a dict."""
        metadata: dict[str, str | int] = {}
        if not metadata_str:
            return metadata

        # Remove brackets if present
        metadata_str = metadata_str.strip("[]")

        # Split by space and parse each key=value pair
        for pair in metadata_str.split():
            if "=" not in pair:
                raise ValueError(
                    f"line {line_number}: metadata '{pair}' needs '='"
                )
            key, value = pair.split("=", 1)
            # Try to convert to int, otherwise keep as string
            try:
                metadata[key] = int(value)
            except ValueError:
                metadata[key] = value

        return metadata

    @classmethod
    def from_file(cls, filepath: str) -> dict[str, Any] | None:
        """Read a map file and return its parsed data.

        Args:
            filepath: Path to the map file.

        Returns:
            The parsed map as a dict, or None if the file has an error.
        """
        result: dict[str, Any] = {
            "nb_drones": 0,
            "zones": [],
            "connections": [],
            "metadata": []
        }
        seen_links: set[frozenset[str]] = set()
        meta: dict[str, str | int] = {}

        try:
            with open(filepath, "r") as layout_file:
                # Check every line from the parsed file
                for line_number, line in enumerate(layout_file, start=1):

                    # Skip empty lines and comments
                    line = line.strip()
                    if not line or line.startswith('#'):
                        continue

                    # Find the metadata index and parse
                    if line.find("[") != -1:
                        i = line.find("[")
                        meta = MapParser.parse_metadata(
                            line[i:], line_number)

                    # Get the drones count
                    if line.startswith("nb_drones"):
                        split = line.split(" ")
                        drones = int(split[1])
                        if drones <= 0:
                            raise ValueError(
                                f"line {line_number}: "
                                "nb_drones must be positive"
                            )
                        result["nb_drones"] = drones

                    is_zone = line.startswith(
                        ("start_hub:", "hub:", "end_hub:"))
                    if is_zone:
                        temp: dict[str, Any] = {}
                        if line.find("[") != -1:
                            i = line.find("[")
                            split = line[:i].split(" ")
                            temp["metadata"] = meta
                        else:
                            split = line.split(" ")
                        try:
                            int(split[2])
                            int(split[3])
                        except ValueError:
                            raise ValueError(
                                f"line {line_number}: "
                                "coordinates must be whole numbers"
                            )
                        zone_meta = temp.get("metadata", {})
                        zone_type = zone_meta.get("zone", "normal")
                        if zone_type not in [z.value for z in ZoneType]:
                            raise ValueError(
                                f"line {line_number}: "
                                f"invalid zone type '{zone_type}'"
                            )
                        max_drones = zone_meta.get("max_drones")
                        if max_drones is not None and (
                            not isinstance(max_drones, int)
                            or max_drones <= 0
                        ):
                            raise ValueError(
                                f"line {line_number}: "
                                "max_drones must be positive"
                            )
                        if line.startswith("start_hub:"):
                            if "start" in result:
                                raise ValueError(
                                    f"line {line_number}: "
                                    "duplicate start_hub"
                                )
                            result["start"] = split[1]
                        if line.startswith("end_hub:"):
                            if "end" in result:
                                raise ValueError(
                                    f"line {line_number}: "
                                    "duplicate end_hub"
                                )
                            result["end"] = split[1]
                        temp["name"] = split[1]
                        temp["x"] = split[2]
                        temp["y"] = split[3]
                        result["zones"].append(dict(temp))

                    if line.startswith("connection"):
                        inner: dict[str, Any] = {}
                        words = line.split(" ")
                        names = words[1].split("-")
                        inner["from"] = names[0]
                        inner["to"] = names[1]
                        inner["capacity"] = 1
                        if "[" in line:
                            bracket_text = line[line.find("["):]
                            metadata = MapParser.parse_metadata(
                                bracket_text, line_number)
                            value = metadata.get("max_link_capacity", 1)
                            if not isinstance(value, int) or value <= 0:
                                raise ValueError(
                                    f"line {line_number}: "
                                    "max_link_capacity must be positive"
                                )
                            inner["capacity"] = value
                        known_zones = {
                            zone["name"] for zone in result["zones"]}
                        for zone_name in (inner["from"], inner["to"]):
                            if zone_name not in known_zones:
                                raise ValueError(
                                    f"line {line_number}: "
                                    f"zone '{zone_name}' is not defined"
                                )
                        link = frozenset({inner["from"], inner["to"]})
                        if link in seen_links:
                            raise ValueError(
                                f"line {line_number}: duplicate connection "
                                f"{inner['from']}-{inner['to']}"
                            )
                        seen_links.add(link)
                        result["connections"].append(dict(inner))

            if "start" not in result or "end" not in result:
                raise ValueError("map needs one start_hub and one end_hub")

        except Exception as e:
            print(f"Error parsing file: {e}")
            return None

        return result


class Config():
    """The map as objects: zones, connections and the start and end zones."""
    def __init__(self, parsed_dict: dict[str, Any]) -> None:
        """Build zones and connections from the parsed map data.

        Args:
            parsed_dict: The dict returned by MapParser.from_file.
        """
        self.nb_drones: int = parsed_dict.get("nb_drones", 0)
        self.zones_by_name: dict[str, Zone] = {}
        self.zones: list[Zone] = []
        self.link_capacity: dict[frozenset[str], int] = {}
        self._build_zones(parsed_dict)
        self.start = self.zones_by_name[parsed_dict["start"]]
        self.end = self.zones_by_name[parsed_dict["end"]]

    def _build_zones(self, parsed_dict: dict[str, Any]) -> None:
        """Pass 1: Create all Zone objects without connections"""
        for zone_data in parsed_dict.get("zones", []):
            zone_type = zone_data.get("metadata", {}).get("zone", "normal")
            zone = Zone(
                name=zone_data["name"],
                x=int(zone_data["x"]),
                y=int(zone_data["y"]),
                metadata=zone_data.get("metadata", {}),
                connection=[],
                type=ZoneType(zone_type),
            )
            self.zones_by_name[zone.name] = zone
            self.zones.append(zone)
            max_drones = zone.metadata.get("max_drones", 1)

            if isinstance(max_drones, int):
                zone.capacity = max_drones
            color = zone.metadata.get("color")
            if isinstance(color, str):
                zone.color = color

        # Pass 2: Link connections between zones
        known = self.zones_by_name
        for connection in parsed_dict.get("connections", []):
            from_name = connection["from"]
            to_name = connection["to"]

            if from_name in known and to_name in known:
                link = frozenset({from_name, to_name})
                self.link_capacity[link] = connection["capacity"]
                from_zone = known[from_name]
                to_zone = known[to_name]
                from_zone.connection.append(to_zone)
                to_zone.connection.append(from_zone)


@dataclass(slots=True, eq=False)
class Zone:
    """One hub on the map that drones can stand on."""
    name: str
    x: int
    y: int
    metadata: dict[str, str | int]
    connection: list["Zone"]
    type: ZoneType = ZoneType.NORMAL
    color: str | None = None
    capacity: int = 1
    link_capacity: int = 1
    cost: int = 1
    drones: int = 0

    # Setting the cost of movement
    def __post_init__(self) -> None:
        """Set how many turns it costs to enter this zone."""
        if self.type == ZoneType.RESTRICTED:
            self.cost = 2
        elif self.type == ZoneType.BLOCKED:
            self.cost = 999
        else:  # NORMAL and PRIORITY
            self.cost = 1

    def __hash__(self) -> int:
        """Hash by name, so zones can be used as dictionary keys."""
        return hash(self.name)


class Drone:
    """One drone and where it is on the map."""
    def __init__(self, start: Zone, location_x: int, location_y: int, id: str):
        """Create a drone standing on the start zone.

        Args:
            start: The zone the drone starts on.
            location_x: The x coordinate of the start zone.
            location_y: The y coordinate of the start zone.
            id: The drone's name, such as D1.
        """
        self.start: Zone = start
        self.x: int = location_x
        self.y: int = location_y
        self.id: str = id
        self.cost: int = 0
        self.path: list[Zone] = []
        self.current: Zone = start
        self.transit: Zone | None = None
