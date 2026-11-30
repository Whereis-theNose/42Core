import sys
from heapq import heappop, heappush
from math import inf
from itertools import count

from Config import Config, Drone, MapParser, Zone, ZoneType
from visualizer import Visualizer


class Pathfinder():
    """Finds routes and builds the distance map."""
    def shortest_path(self, start: Zone, end: Zone) -> list[Zone] | None:
        """Find the cheapest route from start to end (Dijkstra's algorithm).

        Returns:
            The zones in order, or None if there is no route.
        """
        distances: dict[Zone, int] = {start: 0}
        path: dict[Zone, Zone] = {}
        frontier: list[tuple[int, int, Zone]] = [(0, 0, start)]
        tie_breaker = count()

        while frontier:
            current_cost, da_count, current_zone = heappop(frontier)

            if current_cost != distances[current_zone]:
                continue

            if current_zone is end:
                # the same as
                # route = []
                # route.append(end)
                route = [end]
                while route[-1] is not start:
                    route.append(path[route[-1]])
                route.reverse()
                return route  # <- final return

            for neighbor in current_zone.connection:
                if neighbor.type == ZoneType.BLOCKED:
                    continue
                new_cost = current_cost + neighbor.cost
                if new_cost < distances.get(neighbor, inf):
                    distances[neighbor] = new_cost
                    path[neighbor] = current_zone
                    heappush(
                        frontier,
                        (new_cost, next(tie_breaker), neighbor)
                    )

        return None  # <- return if path not found

    def mapping(self, from_zone: Zone) -> dict[Zone, int]:
        """Find the cost from from_zone to every zone (Dijkstra's algorithm).

        Returns:
            A dict from zone to cost. Each cost includes the zone's own cost.
        """
        distances: dict[Zone, int] = {from_zone: 0}
        frontier: list[tuple[int, int, Zone]] = [(0, 0, from_zone)]
        tie_breaker = count()

        while frontier:
            current_cost, _, current_zone = heappop(frontier)

            if current_cost != distances[current_zone]:
                continue

            for neighbor in current_zone.connection:
                if neighbor.type == ZoneType.BLOCKED:
                    continue
                new_cost = current_cost + neighbor.cost
                if new_cost < distances.get(neighbor, inf):
                    distances[neighbor] = new_cost
                    heappush(
                        frontier,
                        (new_cost, next(tie_breaker), neighbor)
                    )
        return distances


class DroneFactory():
    """Creates the drones on the start zone."""
    def __init__(self) -> None:
        """Nothing to set up."""
        pass

    def produce(self, map: Config, num_drones: int) -> list[Drone]:
        """Create num_drones drones named D1, D2, ... on the start zone."""
        drones: list[Drone] = []

        for i in range(num_drones):
            drones.append(
                Drone(map.start, map.start.x, map.start.y, f"D{i + 1}"))

        return drones


class Movement():
    """Runs the simulation, one turn at a time."""
    def __init__(self, config: Config, drones: list[Drone],
                 distances: dict[Zone, int]) -> None:
        """Set up the simulation.

        Args:
            config: The parsed map.
            drones: The drones to move.
            distances: The distance map from Pathfinder.mapping.
        """
        self.config: Config = config
        self.drones: list[Drone] = drones
        self.distances: dict[Zone, int] = distances
        self.turn: int = 0
        self.links_in_use: dict[frozenset[str], int] = {}

    def is_finished(self) -> bool:
        """True when every drone is at the end zone."""
        return all(drone.current is self.config.end and drone.transit is None
                   for drone in self.drones)

    def zone_occupancy(self, zone: Zone) -> int:
        """Count the drones in a zone, including ones entering it."""
        count = 0
        for drone in self.drones:
            if drone.transit is zone:
                count += 1
            elif drone.transit is None and drone.current is zone:
                count += 1
        return count

    def has_room(self, zone: Zone) -> bool:
        """True if a drone can enter the zone. Start and end have no limit."""
        if zone is self.config.start or zone is self.config.end:
            return True
        return self.zone_occupancy(zone) < zone.capacity

    def link_has_room(self, link: frozenset[str]) -> bool:
        """True if the connection has room for one more drone this turn."""
        capacity = self.config.link_capacity.get(link, 1)
        return self.links_in_use.get(link, 0) < capacity

    def choose_next(self, drone: Drone) -> Zone | None:
        """Pick the next zone for one drone, or None to wait.

        Only a free neighbour scoring lower than the current zone is chosen.
        """
        best: Zone | None = None
        here = self.distances.get(drone.current, inf)
        best_score: float = here - drone.current.cost
        for neighbour in drone.current.connection:
            if neighbour.type == ZoneType.BLOCKED:
                continue
            link = frozenset({drone.current.name, neighbour.name})
            if not self.has_room(neighbour) or not self.link_has_room(link):
                continue
            score = self.distances.get(neighbour, inf) - neighbour.cost
            if score < best_score:
                best = neighbour
                best_score = score
        return best

    def turn_move(self) -> str:
        """Move every drone for one turn.

        Returns:
            The moves as one string, like 'D1-a D2-b'. Empty if none moved.
        """
        self.turn += 1
        self.links_in_use = {}
        moves: list[str] = []

        for drone in self.drones:
            if drone.transit is not None:
                drone.current = drone.transit
                drone.transit = None
                moves.append(f"{drone.id}-{drone.current.name}")
                continue

            if drone.current is self.config.end:
                continue

            following = self.choose_next(drone)
            if following is None:
                continue

            link = frozenset({drone.current.name, following.name})
            if not self.has_room(following) or not self.link_has_room(link):
                continue

            self.links_in_use[link] = self.links_in_use.get(link, 0) + 1
            if following.type == ZoneType.RESTRICTED:
                connection_name = f"{drone.current.name}-{following.name}"
                drone.transit = following
                moves.append(f"{drone.id}-{connection_name}")
            else:
                drone.current = following
                moves.append(f"{drone.id}-{following.name}")

        return " ".join(moves)


if __name__ == "__main__":
    parsed_data = MapParser.from_file(sys.argv[1])
    if parsed_data is None:
        print("Failed to parse map file")
        sys.exit(1)

    config = Config(parsed_data)
    if Pathfinder().shortest_path(config.start, config.end) is None:
        print("No route from start to end")
        sys.exit(1)

    drones = DroneFactory().produce(config, config.nb_drones)
    distances = Pathfinder().mapping(config.end)

    visualizer = Visualizer()
    colored = sys.stdout.isatty()
    movement = Movement(config, drones, distances)
    idle_turns = 0
    while (not movement.is_finished() and movement.turn < 1000
           and idle_turns < 10):
        moves = movement.turn_move()
        print(visualizer.turn_render(moves) if colored else moves)
        if colored:
            print(visualizer.zone_states(movement))
        idle_turns = idle_turns + 1 if moves == "" else 0

    if movement.is_finished():
        print(f"Finished in {movement.turn} turns")
    elif idle_turns >= 10:
        print("Stopped: no drone could move for 10 turns (deadlock)")
    else:
        print("Stopped after 1000 turns without finishing")
