"""
Alt-az goto to a sky target leaves M1/M3 room to track (PID_Controller._altaz_track_room). The nearest end solution
can sit just inside a motor limit: a goto from M1 +303 went +120 to M1 +423.5 (z1 +245) and tracking M45 east took
z1 to +260 in 1 h 40 min, where UNWIND turned M1 a whole turn mid-exposure (field 2026-12-05 20:37 and 20:53).
The twin has M1's upper limit pulled in to 200 so a target near the meridian (M1 rising ~17 deg/h as it tracks)
lands within reach of it on the nearest turn.
"""
import os
import sys

import numpy as np
import pytest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'driver')))
sys.path.insert(0, os.path.dirname(__file__))

from kinematics import q_to_azaltroll, theta_to_q                      # noqa: E402
from sim_digital_twin import Twin                                       # noqa: E402

TWIN_ZETA_THETA = np.array([180.0, 45.0, 0.0])      # the twin: theta = zeta + (180, 45, 0), no alignment
START_ZETA = [70.0, -15.0, 0.0]                     # M1 at theta 250
TARGET_THETA = [330.0, 30.0, 0.0]                   # Az 330 Alt 30: the nearest turn is theta1 330 (80 deg), the other -30


def _goto(monkeypatch, z1_max, track_min):
    tw = Twin(monkeypatch, config={"coordinated_speed_control": True, "z1_max_limit": z1_max}, calibrated=True)
    try:
        tw.place(np.asarray(START_ZETA, dtype=float) + TWIN_ZETA_THETA)
        tw.start_tracking()
        tw.run(2.0)
        az, alt, _ = q_to_azaltroll(theta_to_q(*TARGET_THETA))
        tw.goto_radec(*tw.polaris.altaz2radec(alt, az))
        tw.run(150.0)
        assert tw.polaris.goto_complete_at is not None, "the goto never completed"
        z_arrived = np.array(tw.polaris._zeta_meas, dtype=float)
        tw.run(track_min * 60.0)
        return z_arrived, np.array(tw.polaris._zeta_meas, dtype=float)
    finally:
        tw.close()


def test_goto_leaves_tracking_room_on_m1(monkeypatch):
    # z1 limit 200 (margin 10: theta1 <= 370): theta1 330 leaves 40 deg, under 3 h of tracking; theta1 -30 a night's
    z_arrived, z_later = _goto(monkeypatch, 200, 20)
    assert abs(z_arrived[0] - (-210.0)) < 3.0, f"went to z1 {z_arrived[0]:+.1f}, not the turn with room"
    assert -210.0 < z_later[0] < -150.0                  # tracked on up from there, no 360 deg turn


def test_goto_with_room_takes_the_nearest_turn(monkeypatch):
    # the shipped limit (270): theta1 330 has room, so no detour
    z_arrived, _ = _goto(monkeypatch, 270, 0)
    assert abs(z_arrived[0] - 150.0) < 3.0
