import os
import tempfile
import unittest

from Config import Config, Drone, MapParser
from pathfinder import Movement, Pathfinder

HERE = os.path.dirname(os.path.abspath(__file__))
CIRCULAR_MAP = os.path.join(HERE, "maps", "medium", "02_circular_loop.txt")


def build_config(map_text: str) -> Config:
    """Write map text to a temp file and build a Config from it."""
    with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False) as f:
        f.write(map_text)
        path = f.name
    try:
        parsed = MapParser.from_file(path)
        assert parsed is not None, "test map should parse"
        return Config(parsed)
    finally:
        os.remove(path)


def run_simulation(config: Config, n: int) -> tuple[list[str], Movement]:
    """Send n drones along the shared shortest route, up to 100 turns."""
    drones = [Drone(config.start, config.start.x, config.start.y, f"D{i + 1}")
              for i in range(n)]
    distances = Pathfinder().mapping(config.end)
    movement = Movement(config, drones, distances)
    lines: list[str] = []
    while not movement.is_finished() and movement.turn < 100:
        lines.append(movement.turn_move())
    return lines, movement


class TestSimulation(unittest.TestCase):
    """Checks the movement rules on small maps."""

    def test_restricted_zone_takes_two_turns(self) -> None:
        """A restricted zone takes two turns."""
        cfg = build_config(
            "nb_drones: 1\n"
            "start_hub: s 0 0\n"
            "hub: r 1 0 [zone=restricted]\n"
            "end_hub: e 2 0\n"
            "connection: s-r\n"
            "connection: r-e\n"
        )
        lines, _ = run_simulation(cfg, 1)
        self.assertEqual(lines, ["D1-s-r", "D1-r", "D1-e"])

    def test_zone_capacity_blocks_second_drone(self) -> None:
        """A full zone stops a second drone."""
        cfg = build_config(
            "nb_drones: 2\n"
            "start_hub: s 0 0\n"
            "hub: a 1 0\n"
            "end_hub: e 2 0\n"
            "connection: s-a [max_link_capacity=2]\n"
            "connection: a-e [max_link_capacity=2]\n"
        )
        lines, _ = run_simulation(cfg, 2)
        self.assertEqual(lines[0], "D1-a")
        self.assertEqual(lines[1], "D1-e D2-a")
        self.assertEqual(len(lines), 3)

    def test_default_link_capacity_blocks_second_drone(self) -> None:
        """With no capacity set, a connection lets one drone through."""
        cfg = build_config(
            "nb_drones: 2\n"
            "start_hub: s 0 0\n"
            "hub: a 1 0 [max_drones=5]\n"
            "end_hub: e 2 0\n"
            "connection: s-a\n"
            "connection: a-e\n"
        )
        lines, _ = run_simulation(cfg, 2)
        self.assertEqual(lines[0], "D1-a")
        self.assertNotIn("D2-a", lines[0])

    def test_link_capacity_two_lets_two_through(self) -> None:
        """A connection with capacity 2 lets two drones through."""
        cfg = build_config(
            "nb_drones: 2\n"
            "start_hub: s 0 0\n"
            "hub: a 1 0 [max_drones=5]\n"
            "end_hub: e 2 0\n"
            "connection: s-a [max_link_capacity=2]\n"
            "connection: a-e [max_link_capacity=2]\n"
        )
        lines, _ = run_simulation(cfg, 2)
        self.assertEqual(lines[0], "D1-a D2-a")

    def test_end_zone_takes_any_number_of_drones(self) -> None:
        """The end zone has no drone limit."""
        cfg = build_config(
            "nb_drones: 3\n"
            "start_hub: s 0 0\n"
            "end_hub: e 1 0\n"
            "connection: s-e [max_link_capacity=3]\n"
        )
        lines, _ = run_simulation(cfg, 3)
        self.assertEqual(lines, ["D1-e D2-e D3-e"])

    def test_circular_loop_finishes_within_15_turns(self) -> None:
        """The circular map finishes within its target of 15 turns."""
        with open(CIRCULAR_MAP) as f:
            self.assertTrue(f.read())
        parsed = MapParser.from_file(CIRCULAR_MAP)
        assert parsed is not None, "circular map should parse"
        cfg = Config(parsed)
        _, movement = run_simulation(cfg, cfg.nb_drones)
        self.assertTrue(movement.is_finished())
        self.assertLessEqual(movement.turn, 15)


if __name__ == "__main__":
    unittest.main()
