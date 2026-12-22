## Tools

| Task | Tools |
| --- | --- |
| Mathematical animation and diagrams | [Manim](https://www.manim.community/) |
| Web graphics and timelines | [Three.js](https://threejs.org/) · [Remotion](https://www.remotion.dev/) · [HyperFrames](https://github.com/heygen-com/hyperframes) |
| 3D modeling and rendering | [Blender](https://www.blender.org/) · [Infinigen](https://infinigen.org/) |
| Simulation | [Taichi](https://www.taichi-lang.org/) · [MuJoCo](https://mujoco.org/) |
| Encoding and compositing | [FFmpeg](https://ffmpeg.org/) |
| Code generation | [SenseNova-6.8-Code2Video](https://github.com/OpenSenseNova/SenseNova-6.8-Code2Video) |

## Scope and sources

Literature snapshot on **2026-12-22**. This is a curated, evolving index. It includes preprints.

- **Direct work** uses executable code or a structured animation program to produce frames, a simulation or a guide for video synthesis.
- **Related work** covers the reverse task, evaluation, authoring systems and reusable graphics techniques. Some entries in these sections operate on individual images or assets. Their inclusion does not imply an improvement on a Code2Video benchmark.
- **Exclusions** include general text-to-video models without a specific program or graphics connection, ordinary video compression and unrelated programming benchmarks.
- **Discovery** used [arXiv](https://arxiv.org/), [PMLR](https://proceedings.mlr.press/), [ACL Anthology](https://aclanthology.org/), publisher records, project pages and repositories. Queries included Code2Video, code-as-video, Manim, Lottie, motion graphics, simulation code, visual programs, 4D previsualization, generative rendering, shader generation and camera planning. Additional discovery leads came from [zsyverse](https://github.com/zsyverse/awesome-code2video) and [orange90](https://github.com/orange90/awesome-code2video).
- **Counting** uses one row per paper, including separately published demo and research papers. A preprint and its conference version share a row. Each paper has one primary topic. Resource counts refer to rows and may include shared repositories.
- **Link checks** use the paper record, project page and repository description or files where available. Missing links can reflect an unavailable site or an uncertain match. A repository may release only some components.

## Contributing

Open an issue with a paper link, proposed category, project page and author-maintained repository where available. For a pull request, edit [papers.csv](papers.csv) and run `python build.py` with Python 3.9 or newer. Use `python build.py --check` to verify the generated README. This local check validates the index structure and freshness without contacting external sites.
