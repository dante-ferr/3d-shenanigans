"""Color palettes for the massing sketch and hardware-fit mockup."""

from __future__ import annotations

Color = tuple[float, float, float]

# Identification colors for the city massing model. The artist chooses the finished palette.
PLINTH: Color = (0.16, 0.16, 0.18)
GROUND: Color = (0.78, 0.70, 0.52)
WALK: Color = (0.74, 0.76, 0.78)
ROAD: Color = (0.22, 0.24, 0.28)
COURT: Color = GROUND
PARK: Color = (0.46, 0.32, 0.58)
LOAD: Color = (0.72, 0.58, 0.38)
LANTERN: Color = (0.22, 0.72, 0.78)
SCREEN: Color = (0.18, 0.42, 0.78)
FRAME: Color = (0.30, 0.28, 0.26)
STOP: Color = (0.82, 0.74, 0.56)
FILLER: Color = (0.62, 0.70, 0.58)
TOWER: Color = (0.28, 0.58, 0.62)
ARCH: Color = (0.86, 0.68, 0.22)
MONUMENT: Color = (0.82, 0.38, 0.46)
CLOCK: Color = (0.92, 0.86, 0.62)
CAR: Color = (0.90, 0.88, 0.82)
LAMP: Color = (0.92, 0.78, 0.22)
MASS: Color = STOP

# Hardware-fit cutaway colors.
HW_SHELL: Color = (0.28, 0.30, 0.34)
HW_MOTOR: Color = (0.18, 0.20, 0.24)
HW_MOUNT: Color = (0.85, 0.45, 0.15)
HW_PULLEY: Color = (0.78, 0.78, 0.82)
HW_BELT: Color = (0.12, 0.12, 0.14)
HW_BOGIE: Color = (0.90, 0.28, 0.24)
HW_MAGNET: Color = (0.88, 0.88, 0.94)
HW_PCB: Color = (0.12, 0.48, 0.26)
HW_IC: Color = (0.16, 0.16, 0.18)
HW_CONN: Color = (0.82, 0.82, 0.86)
HW_HALL: Color = (0.95, 0.65, 0.15)
