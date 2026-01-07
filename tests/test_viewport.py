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
# test_viewport MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
import unittest
from src.viewport import Viewport


# --------------------------------------------------
# test viewport
# --------------------------------------------------
class TestViewport(unittest.TestCase):

    def test_initial_visible_tiles(self):
        vp = Viewport(512, 512)
        min_x, min_y, max_x, max_y = vp.visible_tiles()

        self.assertGreaterEqual(max_x, min_x)
        self.assertGreaterEqual(max_y, min_y)
    
    def test_move_viewport(self):
        vp = Viewport(256, 256)
        vp.move(-256, -256)

        min_x, min_y, _, _ = vp.visible_tiles()
        self.assertEqual(min_x, 1)
        self.assertEqual(min_y, 1)
