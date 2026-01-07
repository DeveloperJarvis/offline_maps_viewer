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
# viewport MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
from config.settings import TILE_SIZE


# --------------------------------------------------
# viewport
# --------------------------------------------------
class Viewport:
    def __init__(self, width, height, zoom=0):
        self.width = width
        self.height = height
        self.zoom = zoom
        self.offset_x = 0
        self.offset_y = 0
    
    def move(self, dx, dy):
        self.offset_x += dx
        self.offset_y += dy
    
    def set_zoom(self, zoom):
        self.zoom = zoom
    
    def visible_tiles(self):
        min_x = int(-self.offset_x // TILE_SIZE)
        min_y = int(-self.offset_y // TILE_SIZE)
        max_x = int((self.width - self.offset_x) // TILE_SIZE) + 1
        max_y = int((self.height - self.offset_y) // TILE_SIZE) - 1
        return min_x, min_y, max_x, max_y
