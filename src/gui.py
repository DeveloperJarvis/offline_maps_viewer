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
# gui MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
import tkinter as tk
from PIL import ImageTk


# --------------------------------------------------
# gui
# --------------------------------------------------
class GUI:
    def __init__(self, width, height):
        self.root = tk.Tk()
        self.root.title("Offline Maps Viewer")
        self.canvas = tk.Canvas(self.root, width=width, height=height)
        self.canvas.pack()
        self.image_id = None
    
    def bind(self, controller):
        self.canvas.bind("<Button-1>", controller.on_mouse_down)
        self.canvas.bind("<B1-Motion>", controller.on_mouse_drag)
        self.canvas.bind("<MouseWheel>", controller.on_scroll)
    
    def render(self, image):
        tk_img = ImageTk.PhotoImage(image)
        if self.image_id:
            self.canvas.itemconfig(self.image_id, image=tk_img)
        else:
            self.image_id = self.canvas.create_image(
                0, 0, anchor="nw", image=tk_img
            )
        self.canvas.image = tk_img
    
    def start(self):
        self.root.mainloop()
