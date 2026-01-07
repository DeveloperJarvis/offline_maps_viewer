# **Offline Maps Viewer – Low-Level Design (LLD)**

## 📌 Objective

Design a **desktop-based Offline Maps Viewer** that renders map tiles stored locally, allowing users to **pan, zoom, and navigate** maps without an internet connection—similar to a **mini GIS system**.

The system emphasizes:

- Efficient **tile-based rendering**
- Smooth **GUI interaction**
- High-performance **image compositing**
- Minimal memory usage

---

## 🎯 Functional Requirements

1. Load map tiles from local storage
2. Render visible map region based on viewport
3. Support smooth **pan** and **zoom**
4. Display map at multiple zoom levels
5. Handle missing tiles gracefully
6. Cache rendered tiles for performance
7. Display overlays (optional): grid, markers, paths

---

## 🚫 Non-Functional Requirements

- Responsive UI (no blocking on redraw)
- Efficient memory usage
- Platform-independent (Windows/Linux/macOS)
- Scalable to large map datasets
- Offline-only operation

---

## 🧠 Core Concepts

### Tile-Based Mapping

- Map is divided into fixed-size square tiles (e.g., 256×256 pixels)
- Each tile is identified by:

  ```
  (zoom_level, x_tile, y_tile)
  ```

- Only tiles visible in the current viewport are rendered

---

## 🧩 System Components

---

## 1⃣ GUI Layer (Presentation)

### Responsibilities

- Window creation
- Event handling (mouse, keyboard)
- Rendering canvas
- User interaction

### Key Elements

- Main application window
- Drawing surface (canvas)
- Mouse handlers:

  - Drag → pan
  - Scroll → zoom

- Status indicators (zoom level, coordinates)

### Design Considerations

- Double buffering to avoid flicker
- Decoupled from tile loading logic
- Frame redraw throttling

---

## 2⃣ Viewport Manager

### Responsibilities

- Tracks current map view state
- Converts screen coordinates to world coordinates
- Determines which tiles are visible

### Maintains

- Center latitude / longitude
- Zoom level
- Viewport width & height
- Current tile bounds:

  ```
  min_x, max_x, min_y, max_y
  ```

### Output

- List of required tile coordinates for rendering

---

## 3⃣ Tile Coordinate System

### Tile Indexing Model

- Uses **Slippy Map / Web Mercator style tiling**
- Each zoom level doubles tile resolution
- Coordinate transformation:

  - Geographic → tile index
  - Tile index → pixel offset

### Design Notes

- Supports fractional tile offsets for smooth panning
- Decoupled math logic for easy testing

---

## 4⃣ Tile Loader (I/O Layer)

### Responsibilities

- Load tiles from local disk
- Validate tile availability
- Handle missing tiles

### Tile Storage Layout

```
tiles/
└── zoom/
    └── x/
        └── y.png
```

### Behavior

- Lazy loading (only load needed tiles)
- Non-blocking tile access
- Returns placeholder if tile missing

---

## 5⃣ Tile Cache (Memory Optimization)

### Responsibilities

- Store recently used tiles in memory
- Reduce disk I/O
- Improve pan/zoom performance

### Cache Strategy

- LRU (Least Recently Used)
- Size-limited (tile count or memory size)
- Per-zoom-level prioritization

---

## 6⃣ Image Compositor

### Responsibilities

- Assemble multiple tiles into a single frame
- Handle partial tile rendering
- Apply pixel offsets

### Rendering Flow

1. Create off-screen buffer
2. Draw tiles in correct order
3. Apply translation for smooth movement
4. Output composited image to GUI canvas

### Optimization

- Only redraw changed regions
- Reuse cached tile images
- Batch draw operations

---

## 7⃣ Overlay Manager (Optional GIS Features)

### Responsibilities

- Draw non-tile layers:

  - Markers
  - Paths
  - Grid lines

- Coordinate transformation for overlays

### Overlay Types

- Static (points of interest)
- Dynamic (user interaction)
- Debug layers (tile boundaries)

---

## 8⃣ Controller / Event Coordinator

### Responsibilities

- Connect GUI events to viewport updates
- Trigger tile recalculation
- Initiate re-render

### Handles

- Mouse drag → pan logic
- Scroll wheel → zoom logic
- Keyboard shortcuts
- Window resize events

---

## 🔄 Rendering Workflow

```
User Input
   ↓
Viewport Update
   ↓
Tile Range Calculation
   ↓
Tile Cache Lookup
   ↓
Disk Tile Load (if needed)
   ↓
Image Composition
   ↓
Canvas Render
```

---

## 🧪 Error Handling

- Missing tiles → render placeholder
- Corrupted images → fallback tile
- Unsupported zoom → clamp zoom
- Out-of-bounds pan → restrict viewport

---

## ⚙ Performance Considerations

- Render only visible tiles
- Cache aggressively
- Avoid full redraws
- Use off-screen buffers
- Defer disk access from UI thread

---

## 🔌 Extensibility

Designed to support:

- Multiple tile sources
- Vector overlays
- Route visualization
- Coordinate grids
- Export map snapshots
- GPS trace playback

---

## 📊 Example Use Cases

- Offline navigation tool
- GIS learning platform
- Disaster-response map viewer
- Custom map visualization
- Embedded systems mapping UI

---

## 🧠 Interview Talking Points

If asked _“Why tiles?”_:

> “Tiles limit memory usage, allow partial rendering, and scale naturally with zoom levels.”

If asked _“How do you keep UI responsive?”_:

> “By isolating I/O, caching aggressively, and rendering only what’s visible.”

---

## 🔮 Future Enhancements

- Vector tile support
- Spatial indexing
- Label collision avoidance
- GPU-accelerated rendering
- Map projection switching
- Offline search

---

## ✅ Summary

The **Offline Maps Viewer** is a modular, efficient, and scalable system that:

- Mimics real GIS engines
- Works entirely offline
- Emphasizes performance and usability
- Demonstrates strong GUI and graphics fundamentals
