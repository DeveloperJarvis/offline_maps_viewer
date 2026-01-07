# --------------------------------------------------
# -*- Python -*- Compatibility Header
#
# Copyright (C) 2023 Developer Jarvis (Pen Name)
#
# This file is part of the Offline Maps Viewer Library. This library is free
# software; you can redistribute it and/or modify it under the
# terms of the GNU General Public License as published by the
# Free Software Foundation; either version 3, or (at your option)
# any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program. If not, see <https://www.gnu.org/licenses/>.
#
# SPDX-License-Identifier: GPL-3.0-or-later
#
# Offline Maps Viewer - Render map tiles locally like mini GIS system.
#                   Skills: GUI, tiling algorithms, image compositing
#
# Author: Developer Jarvis (Pen Name)
# Contact: https://github.com/DeveloperJarvis
#
# --------------------------------------------------

# --------------------------------------------------
# tile_system MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
import math
from config.settings import TILE_SIZE


def world_to_tile(x, y):
    return int(x // TILE_SIZE), int(y // TILE_SIZE)


def tile_bounds(tile_x, tile_y):
    return (
        tile_x * TILE_SIZE,
        tile_y * TILE_SIZE,
        (tile_x + 1) * TILE_SIZE,
        (tile_y + 1) * TILE_SIZE,
    )


def zoom_scale(zoom):
    return 2 ** zoom
