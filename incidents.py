# Synthetic but realistic plant incident history (Unit 200: ethylene oxide reactor train)
INCIDENTS = [
    "2025-02-11 Reactor R-201 high pressure alarm (PAH-201) at 18.5 bar. Root cause: cooling water control valve TV-201 stuck at 30% open due to instrument air moisture. Fix: switched to bypass cooling, drained air receiver, replaced TV-201 positioner. Downtime 3 h.",
    "2025-03-27 Pump P-105 mechanical seal leak, seal flush plan 53B pressure low. Root cause: nitrogen bladder pre-charge lost in accumulator. Fix: recharged bladder to 80% of operating pressure, seal replaced at next shutdown. Downtime 0 h (standby P-105B started).",
    "2025-05-06 Heat exchanger E-310 outlet temperature rising, delta-P up 40%. Root cause: tube-side fouling from polymer deposits after feed inhibitor ran low. Fix: chemical cleaning (hot caustic circulation), restored inhibitor dosing at 25 ppm. Downtime 14 h.",
    "2025-06-19 Reactor R-201 high temperature alarm (TAH-203) during startup. Root cause: operator ramped feed too fast, exceeded 2 C/min limit. Fix: cut feed, full cooling, retrained shift on ramp procedure SOP-14. Downtime 1.5 h.",
    "2025-08-02 Column C-401 flooding, differential pressure spike. Root cause: reboiler steam trap failure caused overheating and foaming. Fix: replaced steam trap ST-44, added anti-foam injection during recovery. Downtime 6 h.",
    "2025-09-15 Reactor R-201 high pressure alarm (PAH-201) at 17.9 bar. Root cause: relief line PSV-201 inlet partially blocked by polymer buildup, pressure rose with normal cooling. Fix: reduced feed rate, isolated and cleaned PSV inlet, added to quarterly inspection list. Downtime 5 h.",
    "2025-10-30 Compressor K-501 vibration alarm. Root cause: liquid carryover from suction knockout drum level transmitter LT-502 reading low (fouled impulse line). Fix: purged impulse line, recalibrated LT-502. Downtime 2 h.",
    "2025-11-22 Pump P-105 mechanical seal leak again. Root cause: dry running during tank T-100 low level, level switch LSL-100 failed to trip. Fix: replaced LSL-100, added proof test every 6 months. Downtime 4 h.",
]
