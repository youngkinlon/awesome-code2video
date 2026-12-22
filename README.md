# Awesome Code2Video

A curated list of papers, tools, and benchmarks for generating video through executable code.

This list covers both programs that render the final animation and programs that produce a 3D scene or motion guide for a video model.

## Papers

### Educational animation

- [Code2Video: A Code-centric Paradigm for Educational Video Creation](https://proceedings.mlr.press/v306/chen26bx.html) (ICML 2026) — Plans lessons, writes Python animations, and reviews the rendered layout.
- [SGA: Plug&Play Geometric Verification for Educational Video Synthesis](https://arxiv.org/abs/2607.18116) (arXiv 2026) — Checks spatial conflicts in generated Manim scenes.

### 3D scenes and cinematography

- [FilmFlow: Agentic System for 3D Virtual Film Cinematography](https://arxiv.org/abs/2610.30753) (arXiv 2026) — Turns text or reference videos into camera trajectories for dynamic 3D scenes.

### Code-guided video synthesis

- [VideoCoCo: Code-as-CoT for Physically-Consistent Video Generation via an Agentic Dual-Engine System](https://arxiv.org/abs/2607.27380) (arXiv 2026) — Uses Blender simulations to guide video editing.
- [CodeV: Taming Video Generation via Agentic Coding](https://arxiv.org/abs/2612.07890) (arXiv 2026) — Couples programmed scene and motion guides with diffusion-based rendering.

## Benchmarks

- [VibePrevisBench: Evaluating Agentic Coding for 4D Scene Generation in Blender](https://arxiv.org/abs/2611.15789) — Evaluates rendered previews and the 4D scenes behind them.

## Tools

- [Manim](https://www.manim.community/) — Mathematical animation in Python.
- [Blender](https://www.blender.org/) — 3D modeling, animation, simulation, and rendering.
- [Three.js](https://threejs.org/) — 3D graphics in the browser.
- [Remotion](https://www.remotion.dev/) — Programmatic video with React.

## Contributing

Suggestions are welcome. Please include a primary source and a short note on how the project uses code to generate video.
