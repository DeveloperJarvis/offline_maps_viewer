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
# test_tile_loader MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
import unittest
import os
from PIL import Image
from src.tile_loader import TileLoader
from src.exceptions import TileNotFoundError
from config.settings import TILE_PATH, TILE_SIZE


# --------------------------------------------------
# test tile loader
# --------------------------------------------------
class TestTileLoader(unittest.TestCase):

    def setUp(self):
        tile_dir = os.path.join(TILE_PATH, "0", "0")
        os.makedirs(tile_dir, exist_ok=True)

        # Create a valid PNG tile
        img = Image.new("RGB", (TILE_SIZE, TILE_SIZE), (255, 0, 0))
        img.save(os.path.join(tile_dir, "0.png"))
    
    def test_load_existing_tile(self):
        loader = TileLoader()
        img = loader.load(0, 0, 0)
        self.assertEqual(img.size, (TILE_SIZE, TILE_SIZE))
    
    def test_missing_tile_raises(self):
        loader = TileLoader()
        with self.assertRaises(TileNotFoundError):
            loader.load(0, 1, 1)
