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
# controller MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
from config.settings import MIN_ZOOM, MAX_ZOOM


# --------------------------------------------------
# controller
# --------------------------------------------------
class Controller:
    def __init__(self, viewport, redraw_callback):
        self.viewport = viewport
        self.redraw = redraw_callback
        self.last_x = None
        self.last_y = None
    
    def on_mouse_down(self, event):
        self.last_x = event.x
        self.last_y = event.y
    
    def on_mouse_drag(self, event):
        dx = event.x - self.last_x
        dy = event.y - self.last_y
        self.viewport.move(dx, dy)
        self.last_x = event.x
        self.last_y = event.y
        self.redraw()

    def on_scroll(self, event):
        zoom = self.viewport.zoom + (1 if event.delta > 0 else -1)
        zoom = max(MIN_ZOOM, min(MAX_ZOOM, zoom))
        self.viewport.set_zoom(zoom)
        self.redraw()
