# Aziz Graphics App

Aziz Graphics App is a public Dart/Flutter project maintained by Bilal Rajpoot ([@bilal9263612](https://github.com/bilal9263612)).

## About

This repository contains the source code for the Aziz Graphics App, developed in the open. The project is early-stage and actively being improved.

## Maintainer

- GitHub: [@bilal9263612](https://github.com/bilal9263612)
- YouTube: [@virlcliped](https://www.youtube.com/@virlcliped)

## Interests

Open source and AI agents.


## Project structure

- `aziz_graphics_app/` — the Flutter application source code (Dart, with Android/Kotlin and web/HTML parts).
- `README.md` — this document.

## Getting started

1. Clone the repository:

   ```bash
   git clone https://github.com/bilal9263612/aziz-graphics-app.git
   cd aziz-graphics-app/aziz_graphics_app
   ```

2. Install dependencies:

   ```bash
   flutter pub get
   ```

3. Run the app on a connected device or emulator:

   ```bash
   flutter run
   ```

## Status

This is an early-stage, public project. Feedback, issues, and pull requests are welcome.

## Contributing

Contributions are welcome. Please open an issue to discuss larger changes before sending a pull request, and keep changes focused and documented.

## Roadmap

- Improve documentation and setup instructions.
- Add screenshots and usage examples.
- Explore AI-agent workflows to help maintain the project.


## Automation

This repository uses GitHub Actions for continuous integration. The CI workflow in `.github/workflows/ci.yml` runs on pushes and pull requests to `main` (and can be started manually). It verifies the public project files (README and Flutter `pubspec.yaml`), installs Flutter dependencies, and runs `flutter analyze` on the app in `aziz_graphics_app/`.
