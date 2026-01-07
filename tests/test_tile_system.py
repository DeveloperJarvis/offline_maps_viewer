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
# test_tile_system MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
import unittest
from src.tile_system import world_to_tile, tile_bounds


# --------------------------------------------------
# test tile system
# --------------------------------------------------
class TestTileSystem(unittest.TestCase):

    def test_world_to_tile(self):
        self.assertEqual(world_to_tile(0, 0), (0, 0))
        self.assertEqual(world_to_tile(255, 255), (0, 0))
        self.assertEqual(world_to_tile(256, 256), (1, 1))
    
    def test_tile_bounds(self):
        bounds = tile_bounds(1, 2)
        self.assertEqual(bounds, (256, 512, 512, 768))
