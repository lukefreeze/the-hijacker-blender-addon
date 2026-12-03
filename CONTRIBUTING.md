# Contributing to The Hijacker

Thanks for your interest. Bug reports, ideas and fixes are all welcome.

## Reporting a bug
Open an [issue](https://github.com/lukefreeze/the-hijacker-blender-addon/issues/new/choose) and fill in the bug-report form. The most useful thing you can add is the Blender console log (on Windows: `Window > Toggle System Console`). Please include your operating system and Blender version.

## Suggesting something
Open a feature-request issue. Describing what you are trying to do helps more than describing the solution.

## Working on the code
The add-on lives in `blender_sync/`, and the C++ engine is in `src/` and `include/`. The repository's [README](README.md) has an overview of how they fit together.

- **Add-on (Python):** install `blender_sync/Loader.py` from disk in Blender 4.5 or newer, as the README describes under "Build from source".
- **Engine (C++):** on Windows run `build.bat` (Python 3.11 for Blender 4.x) or `build_py313.bat` (Python 3.13 for Blender 5.x). macOS and Linux engines are built by the GitHub Actions workflow in `.github/workflows/build.yml`.
- **Engine tests:** run `python tests/engine/run_tests.py --pybind`. They use a fake audio device, so they need no sound hardware. See `tests/engine/README.md` for details.

## Sending a change
1. Fork the repository and make your change on a branch.
2. Keep each change focused, and run the engine tests if you touched the engine.
3. Open a pull request describing what changed and why. Say which platform and Blender version you tested on.

## Licence
The Hijacker is licensed under GPL-3.0-or-later. By contributing, you agree that your contribution is released under the same licence. See [LICENSE](LICENSE) and [NOTICE.md](NOTICE.md).
