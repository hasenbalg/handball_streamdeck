"""Pure-logic tests for the Stream Deck controller — no hardware,
no socketio, no PIL required (BUTTONS/key_visuals are import-safe)."""

import unittest

from main import BUTTONS, bound_keys, key_visuals, press_payload


class LayoutTest(unittest.TestCase):
    def test_fifteen_core_keys_plus_xl_extras(self):
        self.assertEqual(len(BUTTONS), 18)
        self.assertEqual(bound_keys(15), 15)   # standard deck: core only
        self.assertEqual(bound_keys(32), 18)   # XL: everything

    def test_xl_extras_use_current_scorebug_actions(self):
        allowed = [{"undo_timeout_home": True}, {"undo_timeout_away": True},
                   {"skip_break": True}]
        for i in range(15, 18):
            self.assertTrue(BUTTONS[i].get("xl"))
            self.assertIn(press_payload(i), allowed)

    def test_historical_positions_unchanged(self):
        # muscle memory: keys 0-6 keep their payloads
        payloads = [press_payload(i) for i in range(7)]
        self.assertEqual(payloads[0], {"home_score_change": 1})
        self.assertEqual(payloads[1], {"away_score_change": 1})
        self.assertEqual(payloads[2], {"start_timer": True})
        self.assertEqual(payloads[3], {"stop_timer": True})
        self.assertEqual(payloads[4], {"timeout_home": True})
        self.assertEqual(payloads[5], {"timeout_away": True})
        self.assertEqual(payloads[6], {"side_change": True})

    def test_new_actions_mapped(self):
        used = [press_payload(i) for i in range(15)]
        for action in ({"referee_whistle": True}, {"technical_timeout": True},
                       {"next_period": True}, {"home_score_change": -1},
                       {"away_score_change": -1}, {"passive_home": True},
                       {"passive_away": True}, {"passive_pass": True}):
            self.assertIn(action, used)

    def test_every_key_has_label_and_action(self):
        for btn in BUTTONS:
            self.assertTrue(btn["label"])
            self.assertIsInstance(btn["press"], dict)


class QuotaTest(unittest.TestCase):
    """Timeout keys mirror the scorebug's 2:4 quota view."""

    def test_quota_in_label(self):
        s = {"home_timeouts": {"total": 1, "max": 3}}
        label, _, dot = key_visuals(s, 4)
        self.assertEqual(label, "Home\nTO 1/3")
        self.assertFalse(dot)

    def test_no_state_keeps_plain_label(self):
        label, _, dot = key_visuals({}, 4)
        self.assertEqual(label, "Home\nTimeout")
        self.assertFalse(dot)

    def test_over_quota_gets_red_dot(self):
        s = {"away_timeouts": {"total": 4, "max": 3, "over_total": True}}
        _, _, dot = key_visuals(s, 5)
        self.assertEqual(dot, "over")

    def test_over_half_also_warns(self):
        s = {"home_timeouts": {"total": 3, "max": 3, "over_half": True}}
        _, _, dot = key_visuals(s, 4)
        self.assertEqual(dot, "over")

    def test_break_dot_on_skip_key(self):
        _, _, dot = key_visuals({"break_active": True}, 17)
        self.assertTrue(dot)


class VisualsTest(unittest.TestCase):
    def test_colors_from_state(self):
        s = {"home_color": "#0af", "away_color": "#f33"}
        self.assertEqual(key_visuals(s, 0), ("Home +1", "#0af", False))
        self.assertEqual(key_visuals(s, 1), ("Away +1", "#f33", False))

    def test_missing_state_keys_do_not_raise(self):
        # scorebug payload may evolve — no KeyErrors (#4)
        label, color, dot = key_visuals({}, 7)
        self.assertEqual((label, color, dot), ("Whistle\n(2:8)", None, False))

    def test_dots(self):
        running = {"running": True, "passive_team": "away"}
        self.assertTrue(key_visuals(running, 3)[2])   # stop: running
        self.assertFalse(key_visuals(running, 2)[2])  # start: no dot
        self.assertTrue(key_visuals(running, 13)[2])  # passive away armed
        self.assertFalse(key_visuals(running, 12)[2])  # passive home off
        self.assertTrue(key_visuals(running, 14)[2])   # pass -1: any passive

    def test_signature_is_hashable(self):
        {key_visuals({"running": True}, i) for i in range(15)}


if __name__ == "__main__":
    unittest.main()