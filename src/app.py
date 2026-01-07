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
# app MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
from config.settings import WINDOW_WIDTH, WINDOW_HEIGHT, CACHE_SIZE
from src.gui import GUI
from src.viewport import Viewport
from src.tile_loader import TileLoader
from src.tile_cache import TileCache
from src.compositor import Compositor
from src.controller import Controller
from src.exceptions import TileNotFoundError


# --------------------------------------------------
# app
# --------------------------------------------------
class App:
    def __init__(self):
        self.viewport = Viewport(WINDOW_WIDTH, WINDOW_HEIGHT)
        self.gui = GUI(WINDOW_WIDTH, WINDOW_HEIGHT)
        self.loader = TileLoader()
        self.cache = TileCache(CACHE_SIZE)
        self.compositor = Compositor()
        self.controller = Controller(self.viewport, self.redraw)

        self.gui.bind(self.controller)
    
    def redraw(self):
        tiles = {}
        min_x, min_y, max_x, max_y = self.viewport.visible_tiles()

        for x in range(min_x, max_x):
            for y in range(min_y, max_y):
                key = (self.viewport.zoom, x, y)
                tile = self.cache.get(key)
                if not tile:
                    try:
                        tile = self.loader.load(*key)
                        self.cache.put(key, tile)
                    except TileNotFoundError:
                        continue
                tiles[(x, y)] = tile
        
        image = self.compositor.compose(self.viewport, tiles)
        self.gui.render(image)
    
    def run(self):
        self.redraw()
        self.gui.start()
