"""Smoke tests for the pure logic in tools/. No network, no Stockfish.

Run: python -m unittest discover -s tests -v
Needs python-chess (see requirements-dev.txt).
"""

import json
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import analyze  # noqa: E402
import chess  # noqa: E402
import puzzles  # noqa: E402


class ClockAndOpeningTests(unittest.TestCase):
    def test_clock_seconds(self):
        m = analyze.CLK_RE.search("{[%clk 0:09:58.4]}")
        self.assertAlmostEqual(analyze.clock_seconds(m), 598.4)
        m = analyze.CLK_RE.search("{[%clk 1:00:05]}")
        self.assertEqual(analyze.clock_seconds(m), 3605)

    def test_base_time(self):
        self.assertEqual(analyze.base_time("600"), 600.0)
        self.assertEqual(analyze.base_time("600+5"), 600.0)
        self.assertIsNone(analyze.base_time("1/86400"))

    def test_opening_family_trims_move_suffix(self):
        pgn = '[ECOUrl "https://www.chess.com/openings/Sicilian-Defense-Open-Najdorf-Variation-5.Nc3"]'
        self.assertEqual(analyze.opening_family(pgn), "Sicilian Defense Open Najdorf")
        self.assertIsNone(analyze.opening_family("[Event \"Live Chess\"]"))

    def test_my_side(self):
        game = {"white": {"username": "Alice"}, "black": {"username": "Bob"}}
        old = analyze.USERNAME
        try:
            analyze.USERNAME = "bob"
            self.assertEqual(analyze.my_side(game), "black")
            analyze.USERNAME = "alice"
            self.assertEqual(analyze.my_side(game), "white")
            analyze.USERNAME = "carol"
            self.assertIsNone(analyze.my_side(game))
        finally:
            analyze.USERNAME = old


class StaticExchangeTests(unittest.TestCase):
    def test_see_hanging_queen_is_won_by_a_pawn(self):
        # White pawn on d4 attacks a black queen on e5 that nothing defends.
        board = chess.Board("4k3/8/8/4q3/3P4/8/8/4K3 w - - 0 1")
        self.assertEqual(puzzles.see(board, chess.E5), 900)

    def test_see_defended_pawn_is_not_worth_a_queen(self):
        # Qxe5 wins a pawn but dxe5 takes the queen back: no net gain.
        board = chess.Board("4k3/8/3p4/4p3/8/8/8/4QK2 w - - 0 1")
        self.assertEqual(puzzles.see(board, chess.E5), 0)

    def test_see_empty_square(self):
        self.assertEqual(puzzles.see(chess.Board(), chess.E4), 0)


class MotifTests(unittest.TestCase):
    def test_motifs_of_bad_input_is_empty(self):
        self.assertEqual(puzzles.motifs_of({}), [])
        self.assertEqual(puzzles.motifs_of({"fen": "not a fen", "played": "e4"}), [])
        self.assertEqual(puzzles.motifs_of({"fen": chess.STARTING_FEN, "played": "Qh5"}), [])

    def test_motifs_of_includes_phase(self):
        tags = puzzles.motifs_of(
            {"fen": chess.STARTING_FEN, "played": "e4", "phase": "opening"})
        self.assertIn("opening", tags)
        self.assertEqual(tags, sorted(tags))

    def test_motifs_reproduce_stored_data(self):
        """data/blunders.json carries the motifs puzzles.py computed when it was
        built; recomputing them must give the same answer."""
        blunders = json.loads((ROOT / "data" / "blunders.json").read_text(encoding="utf-8"))
        self.assertTrue(blunders)
        for b in blunders:
            self.assertEqual(puzzles.motifs_of(b), b["motifs"], b["url"])


class DataIntegrityTests(unittest.TestCase):
    def test_game_archives_parse(self):
        files = sorted((ROOT / "data" / "games").glob("*.json"))
        self.assertTrue(files)
        for f in files:
            self.assertRegex(f.name, r"^\d{4}-\d{2}\.json$")
            doc = json.loads(f.read_text(encoding="utf-8"))
            self.assertIsInstance(doc["games"], list, f.name)

    def test_load_games_keeps_only_standard_chess(self):
        games = analyze.load_games()
        self.assertTrue(games)
        self.assertTrue(all(g.get("rules") == "chess" for g in games))

    def test_blunder_records_have_what_the_page_needs(self):
        needed = {"url", "move_no", "color", "played", "best", "eval_before",
                  "cp_loss", "think_seconds", "phase", "fen", "motifs", "date"}
        blunders = json.loads((ROOT / "data" / "blunders.json").read_text(encoding="utf-8"))
        for b in blunders:
            self.assertFalse(needed - b.keys(), b.get("url"))
            self.assertTrue(chess.Board(b["fen"]).is_valid(), b["fen"])
            self.assertRegex(b["date"], re.compile(r"^\d{4}-\d{2}-\d{2}$"))


if __name__ == "__main__":
    unittest.main()
