# 📁 Offline Maps Viewer – Project Structure

```
offline-maps-viewer/
│
├── bin/                              # Executable entry points
│   └── run_viewer.py                # Starts the map viewer application
│
├── config/                           # Configuration files
│   └── settings.py                  # Tile size, cache limits, paths, zoom bounds
│
├── data/                             # Offline map data
│   └── tiles/                       # Map tiles (local)
│       └── {z}/{x}/{y}.png
│
├── logs/                             # Application logs
│   └── viewer.log
│
├── src/                              # Core application source
│   ├── __init__.py
│   │
│   ├── app.py                       # Application bootstrap & main loop
│   ├── gui.py                       # GUI window, canvas, event bindings
│   ├── viewport.py                  # Viewport state & coordinate conversions
│   ├── tile_system.py               # Tile math (zoom/x/y calculations)
│   ├── tile_loader.py               # Disk I/O for loading tiles
│   ├── tile_cache.py                # In-memory LRU cache for tiles
│   ├── compositor.py                # Image compositing & buffering
│   ├── overlays.py                  # Optional GIS overlays (markers, grids)
│   ├── controller.py                # Input handling (pan, zoom, resize)
│   └── exceptions.py                # Custom application exceptions
│
├── tests/                            # Unit & integration tests
│   ├── __init__.py
│   ├── test_tile_system.py          # Tile coordinate math tests
│   ├── test_viewport.py             # Viewport behavior tests
│   ├── test_tile_cache.py           # Cache eviction tests
│   ├── test_tile_loader.py          # Disk loading tests
│   └── test_compositor.py           # Image composition tests
│
├── docs/                             # Design documentation
│   ├── LLD.md                       # Low-Level Design
│   ├── ARCHITECTURE.md              # Component interactions
│   └── PERFORMANCE.md               # Rendering & optimization notes
│
├── requirements.txt                 # Dependencies (GUI, imaging)
├── setup.py                         # Packaging & installation
├── README.md                        # Project documentation
└── LICENSE                          # GPL-3.0 license
```

---

## 🧠 Design Rationale

### Why this structure works well

- **Clear separation of concerns**

  - GUI ≠ rendering ≠ math ≠ I/O

- **Easy extensibility**

  - Vector tiles, GPS tracks, overlays

- **Testability**

  - Tile math and caching logic are isolated

- **Performance-friendly**

  - Rendering and I/O decoupled

- **GIS-aligned**

  - Mirrors real-world mapping engines

---

## 📦 Key Module Responsibilities (Quick Reference)

### `gui.py`

- Window creation
- Canvas drawing
- Frame updates

### `viewport.py`

- Map center, zoom
- Screen ↔ world conversion

### `tile_system.py`

- Tile index calculations
- Zoom-level math

### `tile_loader.py`

- Load tiles from disk
- Placeholder handling

### `tile_cache.py`

- LRU cache implementation

### `compositor.py`

- Merge tiles into one image
- Apply pixel offsets

### `controller.py`

- Mouse and keyboard input
- Pan & zoom logic

---

## 🎯 Interview-Ready Talking Point

If asked _“How does this scale to large maps?”_:

> “Only tiles intersecting the viewport are loaded and rendered. Everything else remains on disk or outside memory.”

---

## 🔮 Easy Extensions

- Multiple tile layers
- Vector overlays
- Label collision avoidance
- Minimap overview
- Map export (PNG)
- GPU acceleration
