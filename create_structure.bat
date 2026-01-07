@echo off

REM Root directory
@REM set ROOT=offline_maps_viewer
set ROOT=.

REM Create directories if they do not exist
if not exist "%ROOT%" mkdir "%ROOT%"
if not exist "%ROOT%\bin" mkdir "%ROOT%\bin"
if not exist "%ROOT%\config" mkdir "%ROOT%\config"
if not exist "%ROOT%\data" mkdir "%ROOT%\data"
if not exist "%ROOT%\data" mkdir "%ROOT%\data\tiles"
if not exist "%ROOT%\docs" mkdir "%ROOT%\docs"
if not exist "%ROOT%\logs" mkdir "%ROOT%\logs"
if not exist "%ROOT%\src" mkdir "%ROOT%\src"
if not exist "%ROOT%\tests" mkdir "%ROOT%\tests"

REM Create files only if they do not exist
REM Python source files (with header)
call :create_py_file "%ROOT%\setup.py"

call :create_py_file "%ROOT%\bin\run_viewer.py"

call :create_py_file "%ROOT%\config\settings.py"

call :create_py_file "%ROOT%\src\__init__.py"
call :create_py_file "%ROOT%\src\app.py"
call :create_py_file "%ROOT%\src\gui.py"
call :create_py_file "%ROOT%\src\viewport.py"
call :create_py_file "%ROOT%\src\tile_system.py"
call :create_py_file "%ROOT%\src\tile_loader.py"
call :create_py_file "%ROOT%\src\tile_cache.py"
call :create_py_file "%ROOT%\src\compositor.py"
call :create_py_file "%ROOT%\src\overlays.py"
call :create_py_file "%ROOT%\src\controller.py"
call :create_py_file "%ROOT%\src\exceptions.py"

call :create_py_file "%ROOT%\tests\__init__.py"
call :create_py_file "%ROOT%\tests\test_tile_system.py"
call :create_py_file "%ROOT%\tests\test_viewport.py"
call :create_py_file "%ROOT%\tests\test_tile_cache.py"
call :create_py_file "%ROOT%\tests\test_tile_loader.py"
call :create_py_file "%ROOT%\tests\test_compositor.py"

REM Non-Python files (empty)
call :create_file "%ROOT%\docs\LLD.md"
call :create_file "%ROOT%\docs\ARCHITECTURE.md"
call :create_file "%ROOT%\docs\PERFORMANCE.md"

call :create_file "%ROOT%\logs\viewer.log"

call :create_file "%ROOT%\requirements.txt"
call :create_file "%ROOT%\README.md"
call :create_file "%ROOT%\LICENSE"

echo Folder structure created (existing files and folders were preserved).
goto :eof

REM -------------------------------------------
REM Create empty file if it does not exist
REM -------------------------------------------

:create_file
if not exist "%~1" (
    type nul > "%~1"
)

exit /b

REM -------------------------------------------
REM Create python file with GPL header
REM -------------------------------------------
:create_py_file
if exist "%~1" exit /b

set FILEPATH=%~1
set FILENAME=%~n1

(
echo # --------------------------------------------------
echo # -*- Python -*- Compatibility Header
echo #
echo # Copyright ^(C^) 2023 Developer Jarvis ^(Pen Name^)
echo #
echo # This file is part of the Offline Maps Viewer Library. This library is free
echo # software; you can redistribute it and/or modify it under the
echo # terms of the GNU General Public License as published by the
echo # Free Software Foundation; either version 3, or ^(at your option^)
echo # any later version.
echo #
echo # This program is distributed in the hope that it will be useful,
echo # but WITHOUT ANY WARRANTY; without even the implied warranty of
echo # MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
echo # GNU General Public License for more details.
echo #
echo # You should have received a copy of the GNU General Public License
echo # along with this program. If not, see ^<https://www.gnu.org/licenses/^>.
echo #
echo # SPDX-License-Identifier: GPL-3.0-or-later
echo #
echo # Offline Maps Viewer - Render map tiles locally like mini GIS system.
echo #                   Skills: GUI, tiling algorithms, image compositing
echo #
echo # Author: Developer Jarvis ^(Pen Name^)
echo # Contact: https://github.com/DeveloperJarvis
echo #
echo # --------------------------------------------------
echo.
echo # --------------------------------------------------
echo # %FILENAME%% MODULE
echo # --------------------------------------------------
echo.
echo # --------------------------------------------------
echo # imports
echo # --------------------------------------------------
echo.
) > "%FILEPATH%"

exit /b