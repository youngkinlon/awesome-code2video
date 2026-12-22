# Graphics for Code2Video

[Back to the paper index](README.md) · [Download the catalog](papers.csv)

A useful comparison starts with a fixed scene program. Render the same scene through different pipelines and check whether each version preserves the requested event. Then repeat with generated programs to measure how much the result depends on code quality.

## Find the bottleneck

| Symptom | What the graphics pipeline can change | Papers to open first |
| --- | --- | --- |
| The agent draws boxes for every object | Give it reusable procedural assets, parameterized geometry and scene layout functions. | [Infinigen](https://arxiv.org/abs/2306.09310) · [Infinigen Indoors](https://arxiv.org/abs/2406.11824) · [ProcFunc](https://arxiv.org/abs/2604.26943) |
| A 2D animation runs but overlaps or loses objects | Represent persistent elements explicitly. Check layout and time-dependent relations before the final render. | [VAnim](https://arxiv.org/abs/2605.01517) · [SGA](https://arxiv.org/abs/2607.18116) · [MoVer](https://arxiv.org/abs/2502.13372) |
| Objects look flat or share one plastic material | Generate editable material graphs. Optimize lighting separately so that a change in illumination can be distinguished from a change in surface properties. | [VLMaterial](https://arxiv.org/abs/2501.18623) · [ShaderAgent](https://github.com/VAST-AI-Research/ShaderAgent/releases/latest/download/ShaderAgent.pdf) · [Adjoint light tracing](https://arxiv.org/abs/2310.02043) |
| A rigid part bends or a character moves unnaturally | Expose joint limits, rig controls and time-dependent transforms to the program. | [ArtiMo](https://arxiv.org/abs/2608.20699) · [GenRA](https://arxiv.org/abs/2612.31658) |
| A bounce or collision changes after video synthesis | Keep simulation states, render a draft and measure the output trajectories against those states. | [GPT4Motion](https://arxiv.org/abs/2311.12631) · [VideoCoCo](https://arxiv.org/abs/2607.27380) · [PhysVideo](https://arxiv.org/abs/2612.03471) |
| The action happens outside the audience's view | Plan camera and object motion together. Check framing, occlusion and the visibility of key events. | [FilmFlow](https://arxiv.org/abs/2610.30753) · [CinemaTraj](https://arxiv.org/abs/2607.26910) · [Pulp Motion](https://arxiv.org/abs/2510.05097) |
| A graybox is controllable but lacks detail | Compare proxy complexity and renderer inputs such as normals, depth and material buffers. | [Coda-DaVinci](https://arxiv.org/abs/2611.26595) · [PrevisWorld](https://arxiv.org/abs/2612.02018) · [RGBX-Next](https://arxiv.org/abs/2608.13929) · [NeuRender](https://arxiv.org/abs/2612.31579) |
| A surface changes when the camera returns | Save persistent world state and compare techniques for retrieving previous appearances with geometry. | [Code World Model](https://arxiv.org/abs/2608.25927) · [MemoRenderer](https://arxiv.org/abs/2611.37359) · [WorldMax](https://arxiv.org/abs/2612.25832) |

## Three reading paths

1. **Direct rendering.** Start with [Code2Video](https://proceedings.mlr.press/v306/chen26bx.html) and [Video-Coder](https://arxiv.org/abs/2611.09894). Compare the cost of verification and revision with [CodeReel](https://arxiv.org/abs/2611.22967). This path is useful for diagrams, typography and exact timing.
2. **Program to proxy to video.** Start with [Scene Co-pilot](https://arxiv.org/abs/2411.18644), [CodeV](https://arxiv.org/abs/2612.07890) and [Program2Video](https://arxiv.org/abs/2612.13678). Track which parts of the scene are specified in code and which details the video model must supply.
3. **Programmable worlds.** Read [WorldDraft](https://arxiv.org/abs/2611.16217) alongside [PROWBench](https://arxiv.org/abs/2610.02205). Then compare [MaLiang](https://arxiv.org/abs/2611.35782) and [MemoRenderer](https://arxiv.org/abs/2611.37359) for different ways to transfer world state to the renderer.

## How to compare pipelines

This section proposes a controlled experiment. Keep the prompt, scene geometry, event timing, camera path, resolution and output duration fixed. Record the full cost of retries and rendering.

| Variant | Change | Question |
| --- | --- | --- |
| Direct render | Flat materials and simple lighting | Did the program implement the event? |
| Physically based render | Materials, lighting and shadows | How much appearance quality comes from the renderer alone? |
| RGB-guided synthesis | Condition a video model on the direct render | Does realism improve while motion and layout stay intact? |
| Geometry-guided synthesis | Supply supported depth, normal or instance maps | Which controls reduce drift at comparable cost? |

Track execution success, event correctness, blind visual preference, consistency at reappearance and cost per usable second separately. Include failed requests in the end-to-end denominator. For a broader comparison, use [Code2Video-Compass](https://arxiv.org/abs/2610.28416) for input modalities, [VibePrevisBench](https://arxiv.org/abs/2611.15789) for scene construction and [MotionGraphicsBench](https://arxiv.org/abs/2611.10592) for programmatic verification.
