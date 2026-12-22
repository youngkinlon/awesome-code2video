# Awesome Code2Video

Research on **writing programs to make videos**. Some programs draw the final frames. Others simulate a world, move a camera or give a video model a visual plan.

**207 papers** · **135 project pages** · **121 code or evaluation links** · [CSV](papers.csv) · [Graphics reading guide](GRAPHICS.md)

## Where to start

| Goal | Start with | What to inspect |
| --- | --- | --- |
| Animate an explanation | [Code2Video](https://proceedings.mlr.press/v306/chen26bx.html) | How a storyboard becomes an executable animation |
| Generate motion graphics | [VAnim](https://arxiv.org/abs/2605.01517) | How sparse SVG updates represent motion |
| Direct a 3D shot | [CodeV](https://arxiv.org/abs/2612.07890) | How a proxy constrains a video model |
| Improve visual fidelity | [WorldDraft](https://arxiv.org/abs/2611.16217) | Whether appearance changes preserve the specified world |
| Test physics | [PhysVideo](https://arxiv.org/abs/2612.03471) | How to compare rendered motion with a simulation |
| Compare coding agents | [Code2Video-Compass](https://arxiv.org/abs/2610.28416) | How text, image and video inputs change the task |

## Browse by topic

The first group focuses on generation. The next two include related tasks and graphics methods that can be used independently of a Code2Video system.

**Code to video**

[Video coding agents](#video-coding-agents) (11) · [Code and video synthesis](#code-and-video-synthesis) (14) · [Persistent worlds](#persistent-worlds) (10) · [Simulation programs](#simulation-programs) (11) · [Educational animation](#educational-animation) (18) · [Motion graphics](#motion-graphics) (17)

**Tasks and evaluation**

[Benchmarks and verification](#benchmarks-and-verification) (16) · [Video to code](#video-to-code) (13) · [Programmatic editing](#programmatic-editing) (4) · [Data storytelling](#data-storytelling) (13) · [Research and lecture videos](#research-and-lecture-videos) (14)

**Graphics for Code2Video**

[Scene construction](#scene-construction) (14) · [Animation and effects](#animation-and-effects) (4) · [Physics and dynamics](#physics-and-dynamics) (8) · [Film production](#film-production) (4) · [Camera and composition](#camera-and-composition) (6) · [Materials and lighting](#materials-and-lighting) (14) · [Generative rendering](#generative-rendering) (14)

**Further reading**

[Surveys](#surveys) (2)

[Tools](#tools) · [Scope and sources](#scope-and-sources) · [Contributing](#contributing)

**Reading the tables**

The title links to the paper. Year follows the linked paper record. **Project** links to a dedicated author page. **Code** indicates implementation files, **Eval** evaluation or benchmark code, **Data** a dataset, **Docs** documentation, **Repo** a repository without a confirmed implementation and **List** a reading list. A dash means no matching public link was verified in this pass. Code has not been tested.

## Code to video

### Video coding agents

Programs for visual storytelling, revision, training and efficient execution.

| Year | Paper | Project | Code & resources |
| --- | --- | --- | --- |
| 2026 | [CineCoder: Training Visual Coding Agents via Agentic RL for Consistent Multi-Shot Video Generation](https://arxiv.org/abs/2611.39699) | — | — |
| 2026 | [Coda-DaVinci: Reimagining Video Generation with Code2Video](https://arxiv.org/abs/2611.26595) | [Project](https://coda-davinci.github.io) | [Code](https://github.com/FrankYang-17/Coda/tree/main/Coda-DaVinci) |
| 2026 | [CodeReel: Accelerating Code-to-Video Agents with Exact Frame Reuse and Blocking-Aware Scheduling](https://arxiv.org/abs/2611.22967) | — | — |
| 2026 | [EcoVid: Efficient Code to Video with a Token-Saving and Geometry-Aware Agent Harness](https://arxiv.org/abs/2611.40472) | — | [Code](https://github.com/yuriYanZeXuan/EcoVid) |
| 2026 | [MaLiang-Harness: A Programmable Path to Image and Video Generation](https://arxiv.org/abs/2609.34309) | [Project](https://gulucaptain.github.io/MaLiang-Harness/) | [Code](https://github.com/gulucaptain/MaLiang-Harness) |
| 2026 | [Neural Rendering Compiler: Generative Video Models as Programmable Renderers](https://arxiv.org/abs/2611.34680) | [Project](https://openraiser.github.io/NeurCo) | [Docs](https://github.com/OpenRaiser/NeurCo) |
| 2026 | [Program2Video: Visual Programs as a Unified Vocabulary for Controllable Video Generation](https://arxiv.org/abs/2612.13678) | [Project](https://program2video.github.io/) | — |
| 2026 | [Reels-RSI: Program-Level Self-Improvement for Code-Rendered Explainer Videos](https://arxiv.org/abs/2610.14495) | — | [Code](https://github.com/agentic-loops-x/Reels-RSI) |
| 2026 | [VibeVideoAgent: Closing the Perceptual Loop for Code-Driven Video Generation](https://arxiv.org/abs/2611.34237) | — | [Code](https://github.com/Kling-Keye/VibeVideoAgent) |
| 2026 | [Video-Coder: Reinforcing Agentic Coding for Video Generation](https://arxiv.org/abs/2611.09894) | [Project](https://cywang735.github.io/Video-Coder/) | [Code](https://github.com/CYWang735/Video-Coder) |
| 2026 | [VideoRSI: Verifiable Self-Improvement for Code-to-Video Generation](https://arxiv.org/abs/2611.38151) | [Project](https://steller-chen.github.io/VideoRSI/) | [Code](https://github.com/Steller-Chen/VideoRSI-code) |

[Back to topics](#browse-by-topic)

### Code and video synthesis

Programs that plan motion, build proxy renders or supervise video generators.

| Year | Paper | Project | Code & resources |
| --- | --- | --- | --- |
| 2026 | [Code-As-Policy Towards Agentic Generative Intelligence](https://arxiv.org/abs/2612.06940) | — | — |
| 2026 | [CodeV: Taming Video Generation via Agentic Coding](https://arxiv.org/abs/2612.07890) | [Project](https://codev-project.github.io) | [Code](https://github.com/robingg1/CodeV) |
| 2026 | [DemoFoundry: Toward Scalable Photorealistic Robot Data with Coding Agents and Generative Rendering](https://arxiv.org/abs/2611.34671) | [Project](https://robbinw.github.io/DemoFoundry-Web) | [Code](https://github.com/RobbinW/DemoFoundry) |
| 2026 | [Design2Real: Programmable Indoor Walkthrough Video Generation from Floor Plans](https://arxiv.org/abs/2612.24569) | [Project](https://chenxi-song.github.io/design2real/) | [Code](https://github.com/Westlake-AGI-Lab/Design2Real) |
| 2026 | [DominoPlanner: Making Physical Dynamics Programmable in Video Generation](https://arxiv.org/abs/2612.02403) | [Project](https://infaaa.github.io/DominoPlanner) | [Repo](https://github.com/inFaaa/DominoPlanner) |
| 2026 | [PhysOPSD: Code as Privilege for Physically Plausible Video Generation](https://arxiv.org/abs/2611.12411) | [Project](https://haroldchen19.github.io/PhysOPSD-site/) | [Repo](https://github.com/aigc3d/PhysOPSD) |
| 2026 | [Simulate, Render, Measure: A Video Generation Agent That Measures Its Own Physics](https://arxiv.org/abs/2612.03471) | [Project](https://lixin.ai/PhysVideo) | [Code](https://github.com/LiXin97/PhysVideo) |
| 2026 | [VideoCoCo: Code-as-CoT for Physically-Consistent Video Generation via an Agentic Dual-Engine System](https://arxiv.org/abs/2607.27380) | [Project](https://micky-li-hd.github.io/VideoCoCo) | [Code](https://github.com/micky-li-hd/VideoCoCo) |
| 2026 | [WorldDraft: If Code Builds the World, Can Video Models Just Render It?](https://arxiv.org/abs/2611.16217) | [Project](https://haroldchen19.github.io/WorldDraft-site/) | [Eval](https://github.com/KevinHuge/WorldDraft) |
| 2025 | [LAMP: Language-Assisted Motion Planning for Controllable Video Generation](https://arxiv.org/abs/2512.03619) | [Project](https://cyberiada.github.io/LAMP/) | [Code](https://github.com/mbkizil/LAMP) |
| 2025 | [MoReGen: Multi-Agent Motion-Reasoning Engine for Code-based Text-to-Video Synthesis](https://arxiv.org/abs/2512.04221) | — | [Code](https://github.com/ostadabbas/MoReGen-Multi-Agent-Motion-Reasoning-Engine) |
| 2024 | [Kubrick: Multimodal Agent Collaborations for Synthetic Video Generation](https://arxiv.org/abs/2408.10453) | [Project](https://xz39.github.io/kubrick) | — |
| 2024 | [Scene Co-pilot: Procedural Text to Video Generation with Human in the Loop](https://arxiv.org/abs/2411.18644) | [Project](https://abolfazl-sh.github.io/Scene_co-pilot_site/) | — |
| 2023 | [GPT4Motion: Scripting Physical Motions in Text-to-Video Generation via Blender-Oriented GPT Planning](https://arxiv.org/abs/2311.12631) | [Project](https://gpt4motion.github.io) | [Code](https://github.com/jiaxilv/GPT4Motion) |

[Back to topics](#browse-by-topic)

### Persistent worlds

Stateful engines and scene programs for multi-shot, interactive and driving videos.

| Year | Paper | Project | Code & resources |
| --- | --- | --- | --- |
| 2026 | [AuraWorld: An Agent Harness for Self-Evolving Code to World](https://arxiv.org/abs/2612.26709) | [Project](https://auraworld-project.github.io) | [Code](https://github.com/NoizAI/AuraWorld) |
| 2026 | [BoxWorld: Let World Engines Control and Video Generators Render](https://arxiv.org/abs/2610.36371) | [Project](https://boxworld-web.github.io) | — |
| 2026 | [CoCode-World: Shared 3D Proxy Representation for Multi-Player World Models](https://arxiv.org/abs/2611.15602) | [Project](https://iapple233.github.io/CCW/) | — |
| 2026 | [Code World Model: Coding Agent as World Brain](https://arxiv.org/abs/2608.25927) | [Project](https://buaacyw.github.io/cwm/) | [Code](https://github.com/buaacyw/code-world-model) |
| 2026 | [DriveBlox: Driving Video Generation from Code-Defined Blocks World with Instance-Level Memory](https://arxiv.org/abs/2612.04169) | [Project](https://minseop-kwak.github.io/DriveBlox/) | [Repo](https://github.com/minseop-kwak/DriveBlox) |
| 2026 | [MaLiang: Painting Playable Game Worlds from Numbers](https://arxiv.org/abs/2611.35782) | [Project](https://yeyinglab.github.io/MaLiang/) | [Code](https://github.com/YeyingLab/MaLiang) |
| 2026 | [MemoRenderer: Code-Driven Generative World Rendering with Geometry-Aligned Memory](https://arxiv.org/abs/2611.37359) | [Project](https://dantargaryen.github.io/memorenderer-project-page/) | [Repo](https://github.com/DanTargaryen/MemoRenderer) |
| 2026 | [Seoul Drive Model: Turning Real-World Streets into Programmable Driving Worlds](https://arxiv.org/abs/2612.11222) | [Project](https://seoul-drive-model.github.io) | — |
| 2026 | [WorldMax: Agentic Long Video Generation from a Code World](https://arxiv.org/abs/2612.25832) | — | [Code](https://github.com/jankinf/WorldMax) |
| 2026 | [Zing-1.0: A Playable World System Built on Controllable Rendering](https://arxiv.org/abs/2611.27336) | [Project](https://zing.loopit.me/) | — |

[Back to topics](#browse-by-topic)

### Simulation programs

Executable descriptions of physical events and dynamic scenes.

| Year | Paper | Project | Code & resources |
| --- | --- | --- | --- |
| 2026 | [ChronoAgentic: A Code-based Multi-Agent World Simulator for Physically Grounded Simulation Construction](https://arxiv.org/abs/2605.14398) | [Project](https://uwsbel.github.io/chrono-agentic-website/) | — |
| 2026 | [Code2Worlds-2: Physically Plausible Agent Harness for Embodied World Simulation](https://arxiv.org/abs/2610.17651) | [Project](https://aigeeksgroup.github.io/Code2Worlds-2) | [Code](https://github.com/AIGeeksGroup/Code2Worlds-2) |
| 2026 | [Code2Worlds: Empowering Coding LLMs for 4D World Generation](https://arxiv.org/abs/2602.11757) | [Project](https://aigeeksgroup.github.io/Code2Worlds) | [Code](https://github.com/AIGeeksGroup/Code2Worlds) |
| 2026 | [Perceptual Self-Reflection in Agentic Physics Simulation Code Generation](https://arxiv.org/abs/2602.12311) | — | — |
| 2026 | [SceneCode: Executable World Programs for Editable Indoor Scenes with Articulated Objects](https://arxiv.org/abs/2605.19587) | [Project](https://scene-code.github.io/) | [Code](https://github.com/wangpuyi/SceneCode) |
| 2026 | [SimWorlds: A Multi-Agent System for Dynamic 3D Scene Creation](https://arxiv.org/abs/2607.01766) | [Project](https://dynsimworlds.github.io) | — |
| 2026 | [Text2Sim: Agentic Physics-Based Simulation Generation with Distilled Expertise](https://arxiv.org/abs/2609.36593) | [Project](https://simulation-intelligence.github.io/Text2Sim) | — |
| 2026 | [Training and Benchmarking Code Generation for Physics-Inspired Animations](https://arxiv.org/abs/2602.10840) | [Project](https://yanan-wang-cs.github.io/SimuScene) | [Code](https://github.com/Yanan-Wang-cs/SimuScene) |
| 2026 | [VisPhyWorld: Probing Physical Reasoning via Code-Driven Video Reconstruction](https://arxiv.org/abs/2602.13294) | [Project](https://tiger-ai-lab.github.io/VisPhyWorld/) | [Code](https://github.com/TIGER-AI-Lab/VisPhyWorld) |
| 2026 | [WorldSolver: Can LLM Agents Simulate the Physical Dynamics via Solver Generation?](https://arxiv.org/abs/2610.08720) | — | [Code](https://github.com/sirujiang/WorldSolver) |
| 2025 | [Programmatic Video Prediction Using Large Language Models](https://arxiv.org/abs/2505.14948) | — | [Code](https://github.com/metro-smiles/ProgGen) |

[Back to topics](#browse-by-topic)

### Educational animation

Manim, whiteboards, algorithms and worked examples.

| Year | Paper | Project | Code & resources |
| --- | --- | --- | --- |
| 2026 | [ALGOGEN: Tool-Generated Verifiable Traces for Reliable Algorithm Visualization](https://aclanthology.org/2026.findings-acl.156/) | — | [Code](https://github.com/MAC-AutoML/ALGOGEN-lab) |
| 2026 | [ANVIL: Analogies and Videos for Lecturers](https://arxiv.org/abs/2605.16295) | — | [Code](https://github.com/yurinoviello/AI_Metaphors) |
| 2026 | [Beyond End-to-End Video Models: An LLM-Based Multi-Agent System for Educational Video Generation](https://arxiv.org/abs/2602.11790) | [Project](https://robitsg.github.io/LASEV) | [Repo](https://github.com/RobitsG/LASEV) |
| 2026 | [Code2Video: A Code-centric Paradigm for Educational Video Creation](https://proceedings.mlr.press/v306/chen26bx.html) | [Project](https://showlab.github.io/Code2Video/) | [Code](https://github.com/showlab/Code2Video) |
| 2026 | [From Content Generation to Learning Support: Pedagogy-Guided Generative Video Tutors for STEM Learning](https://arxiv.org/abs/2609.24083) | — | [Code](https://github.com/Chloe-mxxxxc/Pedagogy-Guided-Generative-Video-Tutors-for-STEM-Learning) |
| 2026 | [LLM2Manim: Pedagogy-Aware AI Generation of STEM Animations](https://arxiv.org/abs/2604.05266) | — | — |
| 2026 | [ManimAgent: Self-Evolving Multimodal Agents for Visual Education](https://arxiv.org/abs/2606.30296) | [Project](https://manimagent.github.io/) | [Code](https://github.com/jwj1342/Paper2Manim) |
| 2026 | [ManimCode: Learning Visual Self-Correction for Educational Animation](https://arxiv.org/abs/2611.08294) | [Project](https://liang-zhengyang.github.io/manimcode/) | — |
| 2026 | [PhysicsSolutionAgent: Towards Multimodal Explanations for Numerical Physics Problem Solving](https://arxiv.org/abs/2601.13453) | — | [Code](https://github.com/f20220374/PhysicsSolutionAgent) |
| 2026 | [See Before You Code: Learning Visual Priors and Spatial Grounding for Educational Animation Generation](https://arxiv.org/abs/2605.15585) | — | [Code](https://github.com/AI4Learning-Club/OmniManim) |
| 2026 | [SGA: Plug & Play Geometric Verification for Educational Video Synthesis](https://aclanthology.org/2026.findings-emnlp.454/) | [Project](https://jhedlp.github.io/projects/sga) | — |
| 2026 | [Speech-Synchronized Whiteboard Generation via VLM-Driven Structured Drawing Representations](https://arxiv.org/abs/2603.25870) | — | — |
| 2026 | [Training and Agentic Inference Strategies for LLM-based Manim Animation Generation](https://arxiv.org/abs/2604.18364) | — | [Code](https://github.com/SuienS/manim-trainer) |
| 2025 | [Large Language Model Approaches to Educational Video Generation Using Manim](https://link.springer.com/chapter/10.1007/978-3-032-07938-1_26) | — | [Repo](https://github.com/SuienS/manim-trainer) |
| 2025 | [Manim for STEM Education: Visualizing Complex Problems Through Animation](https://arxiv.org/abs/2510.01187) | — | — |
| 2025 | [Manimator: Transforming Research Papers into Visual Explanations](https://arxiv.org/abs/2507.14306) | [Project](https://samarth777.github.io/projects/manimator) | [Code](https://github.com/HyperCluster-Tech/manimator) |
| 2025 | [TeachMaster: Generative Teaching via Code](https://arxiv.org/abs/2601.04204) | [Project](https://www.teachmaster.cn/) | — |
| 2025 | [TheoremExplainAgent: Towards Video-based Multimodal Explanations for LLM Theorem Understanding](https://arxiv.org/abs/2502.19400) | [Project](https://tiger-ai-lab.github.io/TheoremExplainAgent/) | [Code](https://github.com/TIGER-AI-Lab/TheoremExplainAgent) |

[Back to topics](#browse-by-topic)

### Motion graphics

SVG, Lottie, CSS, typography and editable motion representations.

| Year | Paper | Project | Code & resources |
| --- | --- | --- | --- |
| 2026 | [fog: Generating Expressive Motion through Layered Function Composition of Code for Heider-Simmel Animation](https://arxiv.org/abs/2607.07952) | — | — |
| 2026 | [LiveSVG: Zero-Shot SVG Animation via Video Generation](https://arxiv.org/abs/2605.30174) | [Project](https://levymsn.github.io/LiveSVG) | — |
| 2026 | [LottieGPT: Tokenizing Vector Animation for Autoregressive Generation](https://arxiv.org/abs/2604.11792) | [Project](https://lottiegpt.github.io/) | [Repo](https://github.com/yisuanwang/LottieGPT) |
| 2026 | [OmniLottie: Generating Vector Animations via Parameterized Lottie Tokens](https://arxiv.org/abs/2603.02138) | [Project](https://openvglab.github.io/OmniLottie/) | [Code](https://github.com/OpenVGLab/OmniLottie) |
| 2026 | [Self-Consistency for LLM-Based Motion Trajectory Generation and Verification](https://arxiv.org/abs/2603.29301) | [Project](https://majiaju.io/trajectory-self-consistency) | [Code](https://github.com/jama1017/trajectory-self-consistency) |
| 2026 | [VAnim: Rendering-Aware Sparse State Modeling for Structure-Preserving Vector Animation](https://arxiv.org/abs/2605.01517) | [Project](https://yukinonooo.github.io/VAnimProject) | — |
| 2025 | [AnyAni: An Interactive System with Generative AI for Animation Effect Creation and Code Understanding in Web Development](https://arxiv.org/abs/2506.21962) | — | — |
| 2025 | [Decomate: Leveraging Generative Models for Co-Creative SVG Animation](https://arxiv.org/abs/2511.06297) | [Project](https://huggingface.co/spaces/PrompTartLAB/Decomate) | — |
| 2025 | [Integrating Large Language Models into Text Animation: An Intelligent Editing System with Inline and Chat Interaction](https://arxiv.org/abs/2506.10762) | — | — |
| 2025 | [InternSVG: Towards Unified SVG Tasks with Multimodal Large Language Models](https://arxiv.org/abs/2510.11341) | [Project](https://hmwang2002.github.io/release/internsvg) | [Code](https://github.com/hmwang2002/InternSVG) |
| 2025 | [MG-Gen: Single Image to Motion Graphics Generation](https://arxiv.org/abs/2504.02361) | [Project](https://cyberagentailab.github.io/mggen/) | [Code](https://github.com/CyberAgentAILab/MG-GEN) |
| 2025 | [MoVer: Motion Verification for Motion Graphics Animations](https://arxiv.org/abs/2502.13372) | [Project](https://mover-dsl.github.io) | [Code](https://github.com/jama1017/MoVer) |
| 2025 | [Vector Prism: Animating Vector Graphics by Stratifying Semantic Structure](https://arxiv.org/abs/2512.14336) | [Project](https://yeolj00.github.io/personal-projects/vector-prism) | — |
| 2024 | [Keyframer: Empowering Animation Design using Large Language Models](https://arxiv.org/abs/2402.06071) | — | [Code](https://github.com/apple/ml-keyframer) |
| 2024 | [LogoMotion: Visually-Grounded Code Synthesis for Creating and Editing Animation](https://arxiv.org/abs/2405.07065) | — | — |
| 2023 | [Editing Motion Graphics Video via Motion Vectorization and Transformation](https://arxiv.org/abs/2309.14642) | [Project](https://sxzhang25.github.io/publications/motion-vectorization.html) | [Code](https://github.com/sxzhang25/MotionVectorization-ProgramTransformation) |
| 2020 | [DeepSVG: A Hierarchical Generative Network for Vector Graphics Animation](https://arxiv.org/abs/2007.11301) | [Project](https://alexandre01.github.io/deepsvg/) | [Code](https://github.com/alexandre01/deepsvg) |

[Back to topics](#browse-by-topic)

## Tasks and evaluation

### Benchmarks and verification

Generation quality, compliance, animation understanding and provenance.

| Year | Paper | Project | Code & resources |
| --- | --- | --- | --- |
| 2026 | [Beyond Screenshots: Evaluating VLMs' Understanding of UI Animations](https://arxiv.org/abs/2604.26148) | — | [Data](https://github.com/HumanAILab/AniMINT) |
| 2026 | [Code2Video-Compass: A Comprehensive Benchmark for General-Purpose Code-Based Video Generation across T2V, I2V, and V2V](https://arxiv.org/abs/2610.28416) | [Project](https://code2video-compass.github.io/) | [Eval](https://github.com/code2video-compass/Code2Video-Compass) |
| 2026 | [FrontierAnimation: Benchmarking the Limits of Coding Agents on Complex 2D and 3D Animation Tasks](https://arxiv.org/abs/2612.33372) | — | — |
| 2026 | [FrontierVideo: Benchmarking Coding Agents for Professional Video Production](https://arxiv.org/abs/2611.39988) | [Project](https://frontiervideo.github.io) | [Eval](https://github.com/FrontierVideo/FrontierVideo) |
| 2026 | [ManiBench: A Benchmark for Testing Visual-Logic Drift and Syntactic Hallucinations in Manim Code Generation](https://arxiv.org/abs/2603.13251) | — | [Eval](https://github.com/nabin2004/ManiBench) |
| 2026 | [MotionGraphicsBench: Evaluating Motion Graphics Generation with Programmatic Verification](https://arxiv.org/abs/2611.10592) | [Project](https://motion-graphics-bench.github.io/) | — |
| 2026 | [PhysCodeBench: Benchmarking Physics-Aware Symbolic Simulation of 3D Scenes via Self-Corrective Multi-Agent Refinement](https://arxiv.org/abs/2604.23580) | [Project](https://sealical.github.io/physcodebench) | — |
| 2026 | [PrevisWorld: Benchmarking Agentic Video Creation through Multi-Level 3D Previsualization](https://arxiv.org/abs/2612.02018) | [Project](https://previsworld.github.io/) | [Eval](https://github.com/PrevisWorld/PrevisWorld) |
| 2026 | [PRISM: A Benchmark for Programmatic Spatial-Temporal Reasoning](https://arxiv.org/abs/2605.19382) | — | [Eval](https://github.com/positionprivacy/PRISM) |
| 2026 | [PROWBench: Do Video Models Render What the Program Specifies?](https://arxiv.org/abs/2610.02205) | [Project](https://alaya-lab.github.io/PROWBench) | [Eval](https://github.com/AlayaLab/PROWBench) |
| 2026 | [ReelCodeBench: Can Frontier LLMs Edit What They Rebuild?](https://arxiv.org/abs/2611.36565) | [Project](https://mrakas.github.io/reelcode) | [Eval](https://github.com/mrakas/reelcode) |
| 2026 | [The Evidence Is Not in the Pixels: Code-Rendered AI Video and the Limits of Artifact-Based Detection and Labeling](https://arxiv.org/abs/2612.32296) | — | [Eval](https://github.com/boryzoo/code-rendered-video-evidence) |
| 2026 | [VibePrevisBench: Evaluating Agentic Coding for 4D Scene Generation in Blender](https://arxiv.org/abs/2611.15789) | [Project](https://vibeprevisbench.github.io/) | [Eval](https://github.com/vibeprevisbench/vibeprevisbench) |
| 2026 | [VibeVideoBench: Evaluating Multimodal Agents on Code-Driven Video Generation](https://arxiv.org/abs/2610.35864) | [Project](https://vibevideobench.github.io) | — |
| 2026 | [VS-Code Bench: Evaluating Coding Agents as General-Purpose Visual Problem Solvers](https://arxiv.org/abs/2612.34255) | — | [Eval](https://github.com/Zed-deZ/VS-Code-Bench) |
| 2025 | [VisualEDU: A Benchmark for Assessing Coding and Visual Comprehension through Educational Problem-Solving Video Generation](https://aclanthology.org/2025.findings-emnlp.889/) | — | [Eval](https://github.com/UchihaIchigo/VisualEDU) |

[Back to topics](#browse-by-topic)

### Video to code

Recovering editable programs, scene geometry and simulations from rendered observations.

| Year | Paper | Project | Code & resources |
| --- | --- | --- | --- |
| 2026 | [4DCodeBench: Benchmarking Agents on Inverse Graphics of Dynamic Scenes](https://arxiv.org/abs/2610.03715) | [Project](https://4dcodebench.com/) | [Eval](https://github.com/4DCodeBench/4DCodeBench) |
| 2026 | [Animation2Code: Evaluating Temporal Visual Reasoning in Video-to-Code Generation](https://arxiv.org/abs/2606.28593) | [Project](https://anya-ji.github.io/animation2code-website) | [Code](https://github.com/anya-ji/animation2code) |
| 2026 | [AnimWeb-Bench: Benchmarking Animated Webpage Code Generation from Videos](https://arxiv.org/abs/2611.09769) | [Project](https://starry1001.github.io/AnimWeb-Bench-website/) | [Eval](https://github.com/starry1001/AnimWeb) |
| 2026 | [Code-as-VAE: Executable Program Latents for Video Reconstruction](https://arxiv.org/abs/2612.22347) | — | [Code](https://github.com/yhz5613813/Code-as-VAE) |
| 2026 | [CodeCap-Bench: Can Code Serve as a Good Video Caption?](https://arxiv.org/abs/2610.37341) | — | [Eval](https://github.com/FrankYang-17/Coda/tree/main/CodeCap-Bench) |
| 2026 | [CodingDINO: Learning to Represent What We See as Code with Agentic Reinforcement Learning](https://arxiv.org/abs/2611.40817) | [Project](https://skywalker-yqz.github.io/CodingDINO/) | [Code](https://github.com/Skywalker-yqz/CodingDINO) |
| 2026 | [ExecWorld: Sim-Ready World Modeling from Embodied Videos via Task-Execution Feedback](https://arxiv.org/abs/2612.31059) | [Project](https://execworld.github.io/) | [Repo](https://github.com/ExecWorld/execworld) |
| 2026 | [MAVE: Reconstructing Editable 3D Blockouts from Film Shots](https://arxiv.org/abs/2611.22464) | [Project](https://yfchang-cv.github.io/MAVE/) | [Code](https://github.com/yfChang-cv/MAVE) |
| 2026 | [PhysCodeGym: Benchmarking Coding Agents for Physically Verifiable 4D Reconstruction](https://arxiv.org/abs/2610.17288) | — | [Eval](https://github.com/ShaoShuai0605/PhysCodeGym) |
| 2026 | [PhySimCode: A Benchmark and Evaluation Method for Physics Video to Code Generation](https://arxiv.org/abs/2610.15722) | [Project](https://sourajakundu.github.io/PhySimCode/) | [Eval](https://github.com/SourajaKundu/PhySimCode) |
| 2026 | [Re-enact, Don't Reconstruct: Compiling Human Videos into Physically Grounded Humanoid Data](https://arxiv.org/abs/2612.01632) | [Project](https://bigdraw.github.io/ReEnact/) | — |
| 2026 | [Video2Code: Generating Interactive Webpages from UI Videos via Action-Aware Revisit](https://arxiv.org/abs/2606.20711) | — | — |
| 2026 | [Video2World: Benchmarking Coding Agents for Interactive World Modeling from Embodied Videos](https://arxiv.org/abs/2610.04432) | [Project](https://aetherlabsai.github.io/Video2World) | [Eval](https://github.com/AetherLabsAI/Video2World) |

[Back to topics](#browse-by-topic)

### Programmatic editing

Editing existing footage, motion or executable visual artifacts.

| Year | Paper | Project | Code & resources |
| --- | --- | --- | --- |
| 2026 | [Agentic Video Motion Editing with Point Tracks](https://arxiv.org/abs/2612.17336) | [Project](https://agentic-video-motion-editing.github.io/) | [Code](https://github.com/cdfan0627/Agentic-Video-Motion-Editing) |
| 2026 | [AVCodeEdit: Benchmarking Coding Agents on Audio-Video Editing](https://arxiv.org/abs/2611.41298) | [Project](https://avcodeedit.github.io) | — |
| 2026 | [FrontierCutBench: Benchmarking AI Agents for Professional Video Editing and Creation](https://arxiv.org/abs/2612.29424) | [Project](https://lab.einsia.ai/frontiercutbench) | [Eval](https://github.com/Einsia/FrontierCutBench) |
| 2026 | [VEDIT-Bench: A Unified Benchmark for Evaluating Coding Agents on Programmatic Video Editing from Undescribed Instructions](https://arxiv.org/abs/2611.38660) | [Project](https://haoyuyao.github.io/VEDIT-Bench) | [Eval](https://github.com/HaoyuYao/VEDIT-Bench) |

[Back to topics](#browse-by-topic)

### Data storytelling

Chart animation, visual narratives and animated maps.

| Year | Paper | Project | Code & resources |
| --- | --- | --- | --- |
| 2026 | [DataMagic: Authoring Data Videos through Declarative Multi-Agent Orchestration](https://arxiv.org/abs/2609.33403) | [Project](https://datamagic-home.github.io/) | [Code](https://github.com/HKUSTDial/DataMagic) |
| 2026 | [DataMagic: Transforming Tabular Data into Data Insight Video](https://arxiv.org/abs/2606.20388) | [Project](https://datamagic-home.github.io/) | [Code](https://github.com/HKUSTDial/DataMagic) |
| 2026 | [DATAREEL: Automated Data-Driven Video Story Generation with Animations](https://arxiv.org/abs/2604.25220) | [Project](https://data-reel.github.io/) | [Code](https://github.com/vis-nlp/DataReel) |
| 2026 | [DVBench: Benchmarking MLLMs for Understanding Dynamic Charts and Narratives in Data Videos](https://arxiv.org/abs/2608.29711) | [Project](https://bomiaowang.github.io/DVBench/) | [Code](https://github.com/BomiaoWang/DVBench) |
| 2025 | [DataSway: Vivifying Metaphoric Visualization with Animation Clip Generation and Coordination](https://arxiv.org/abs/2507.22051) | [Project](https://shellywhen.github.io/projects/DataSway) | [Code](https://github.com/shellywhen/DataSway) |
| 2025 | [MapStory: Prototyping Editable Map Animations with LLM Agents](https://arxiv.org/abs/2505.21966) | — | — |
| 2025 | [OpusAnimation: Code-Based Dynamic Chart Generation](https://arxiv.org/abs/2510.03341) | — | — |
| 2024 | [Data Playwright: Authoring Data Videos with Annotated Narration](https://arxiv.org/abs/2410.03093) | [Project](https://datavideos.github.io/Data-Playwright) | — |
| 2024 | [From Data to Story: Towards Automatic Animated Data Video Creation with LLM-based Multi-Agent Systems](https://arxiv.org/abs/2408.03876) | — | — |
| 2024 | [Narrative Player: Reviving Data Narratives with Visuals](https://arxiv.org/abs/2410.03268) | [Project](https://datavideos.github.io/Narrative_Player) | — |
| 2023 | [Data Player: Automatic Generation of Data Videos with Narration-Animation Interplay](https://arxiv.org/abs/2308.04703) | [Project](https://datavideos.github.io/Data_Player) | — |
| 2023 | [WonderFlow: Narration-Centric Design of Animated Data Videos](https://arxiv.org/abs/2308.04040) | [Project](https://datavideos.github.io/WonderFlow) | — |
| 2022 | [DataTV: Streaming Data Videos for Storytelling](https://arxiv.org/abs/2210.08175) | — | — |

[Back to topics](#browse-by-topic)

### Research and lecture videos

Figure explanations, presentation timelines and narrated slide systems.

| Year | Paper | Project | Code & resources |
| --- | --- | --- | --- |
| 2026 | [Bespoke: Generating MOOC-Quality Industry-Personalized Lecture Videos at Scale](https://arxiv.org/abs/2609.26540) | — | — |
| 2026 | [Code2LiveDeck: Agentic Generation of Dynamic Presentations](https://arxiv.org/abs/2612.11425) | [Project](https://ruize-ma.github.io/Code2LiveDeck/) | [Code](https://github.com/Ruize-Ma/Code2LiveDeck) |
| 2026 | [FigAct: Turning Scientific Figures into Active Canvases for Explanation](https://arxiv.org/abs/2609.36190) | — | — |
| 2026 | [Helping Figures Tell their Story! Paper-Grounded Video Generation Explaining Complex Scientific Figures](https://arxiv.org/abs/2606.12576) | [Project](https://minard.vercel.app/) | — |
| 2026 | [mPresenter: An Agentic Framework for Generating Multilingual Presentation Videos from Scientific Papers](https://aclanthology.org/2026.findings-acl.805/) | — | [Code](https://github.com/aialt/mpresenter) |
| 2026 | [OmniPresent: Generating Coherent Presentation Suites from Scientific Papers](https://arxiv.org/abs/2607.02590) | [Project](https://mqleet.github.io/OmniPresent_Page) | — |
| 2026 | [PaperX: A Unified Framework for Multimodal Academic Presentation Generation with Scholar DAG](https://arxiv.org/abs/2602.03866) | — | [Code](https://github.com/yutao1024/PaperX) |
| 2026 | [PresentAgent-2: Towards Generalist Multimodal Presentation Agents](https://arxiv.org/abs/2605.11363) | [Project](https://aigeeksgroup.github.io/PresentAgent-2) | [Code](https://github.com/AIGeeksGroup/PresentAgent-2) |
| 2026 | [ResearchStudio-Reel: Automate the Last Mile of Research from Paper to Poster, Video, and Blog](https://arxiv.org/abs/2607.04438) | [Project](https://aka.ms/ResearchStudio) | [Code](https://github.com/microsoft/ResearchStudio) |
| 2025 | [Animation Needs Attention: A Holistic Approach to Slides Animation Comprehension with Visual-Language Models](https://arxiv.org/abs/2507.03916) | — | — |
| 2025 | [Generating Narrated Lecture Videos from Slides with Synchronized Highlights](https://arxiv.org/abs/2505.02966) | — | — |
| 2025 | [Paper2Video: Automatic Video Generation from Scientific Papers](https://arxiv.org/abs/2510.05096) | [Project](https://showlab.github.io/Paper2Video/) | [Code](https://github.com/showlab/Paper2Video) |
| 2025 | [PresentAgent: Multimodal Agent for Presentation Video Generation](https://arxiv.org/abs/2507.04036) | — | [Code](https://github.com/AIGeeksGroup/PresentAgent) |
| 2025 | [VideoAgent: Personalized Synthesis of Scientific Videos](https://arxiv.org/abs/2509.11253) | — | [Code](https://github.com/ZX-Chan/VideoAgent) |

[Back to topics](#browse-by-topic)

## Graphics for Code2Video

### Scene construction

Blender scripting, procedural geometry, asset reuse and scene editing.

| Year | Paper | Project | Code & resources |
| --- | --- | --- | --- |
| 2026 | [3DCodeVerse: Exploring 3D Worlds as Code](https://arxiv.org/abs/2610.22341) | [Project](https://3dcodeverse.com/) | [Code](https://github.com/gaoypeng/3dcodeverse) |
| 2026 | [BlenderFORGE: Framework for Optimizing Reactive 3D-Graphics Editing Ability of MLLMs](https://arxiv.org/abs/2611.10768) | [Project](https://sensetime-fvg.github.io/BlenderFORGE/) | [Code](https://github.com/SenseTime-FVG/BlenderFORGE) |
| 2026 | [Code4Scene: Benchmarking Coding Agents for Constructing and Editing 3D Scenes](https://arxiv.org/abs/2609.36777) | [Project](https://simworld.org/code4scene) | [Eval](https://github.com/SimWorld-AI/Code4Scene) |
| 2026 | [ProcFunc: Function-Oriented Abstractions for Procedural 3D Generation in Python](https://arxiv.org/abs/2604.26943) | — | [Code](https://github.com/princeton-vl/procfunc) |
| 2026 | [Thinking in Blender: Staged Executable Inverse Graphics with Vision-Language Models](https://arxiv.org/abs/2606.02580) | — | — |
| 2025 | [BlenderGym: Benchmarking Foundational Model Systems for Graphics Editing](https://arxiv.org/abs/2504.01786) | [Project](https://blendergym.github.io) | [Eval](https://github.com/richard-guyunqi/BlenderGym-Open) |
| 2025 | [LL3M: Large Language 3D Modelers](https://arxiv.org/abs/2508.08228) | [Project](https://threedle.github.io/ll3m) | — |
| 2025 | [WorldCraft: Photo-Realistic 3D World Creation and Customization via LLM Agents](https://arxiv.org/abs/2502.15601) | — | — |
| 2024 | [BlenderAlchemy: Editing 3D Graphics with Vision-Language Models](https://arxiv.org/abs/2404.17672) | [Project](https://ianhuang0630.github.io/BlenderAlchemyWeb) | [Code](https://github.com/ianhuang0630/BlenderAlchemyOfficial) |
| 2024 | [BlenderLLM: Training Large Language Models for Computer-Aided Design with Self-improvement](https://arxiv.org/abs/2412.14203) | — | [Code](https://github.com/FreedomIntelligence/BlenderLLM) |
| 2024 | [Infinigen Indoors: Photorealistic Indoor Scenes using Procedural Generation](https://arxiv.org/abs/2406.11824) | [Project](https://infinigen.org) | [Code](https://github.com/princeton-vl/infinigen) |
| 2024 | [SceneCraft: An LLM Agent for Synthesizing 3D Scene as Blender Code](https://arxiv.org/abs/2403.01248) | — | — |
| 2023 | [3D-GPT: Procedural 3D Modeling with Large Language Models](https://arxiv.org/abs/2310.12945) | [Project](https://chuny1.github.io/3DGPT/3dgpt.html) | [Code](https://github.com/Chuny1/3DGPT) |
| 2023 | [Infinite Photorealistic Worlds using Procedural Generation](https://arxiv.org/abs/2306.09310) | [Project](https://infinigen.org) | [Code](https://github.com/princeton-vl/infinigen) |

[Back to topics](#browse-by-topic)

### Animation and effects

Rig animation, articulation, procedural effects and shot continuity.

| Year | Paper | Project | Code & resources |
| --- | --- | --- | --- |
| 2026 | [ArtiMo: Agent-Driven Articulated Mesh Animation](https://arxiv.org/abs/2608.20699) | [Project](https://zou-2004.github.io/ArtiMo/) | [Code](https://github.com/Zou-2004/ArtiMo) |
| 2026 | [GenRA: End-to-end Framework for LLM-Driven Animation of Rigged 3D Models](https://arxiv.org/abs/2612.31658) | [Project](https://macpaw.github.io/GenRA) | [Code](https://github.com/MacPaw/GenRA) |
| 2026 | [ParticleGen: A Multi-Agent System for Particle Effects Generation](https://arxiv.org/abs/2608.00629) | [Project](https://particlegen.github.io) | — |
| 2026 | [StoryBlender: Inter-Shot Consistent and Editable 3D Storyboard with Spatial-temporal Dynamics](https://arxiv.org/abs/2604.03315) | [Project](https://engineeringai-lab.github.io/StoryBlender/) | [Code](https://github.com/EngineeringAI-LAB/StoryBlender) |

[Back to topics](#browse-by-topic)

### Physics and dynamics

Simulation, physical control and deformable representations.

| Year | Paper | Project | Code & resources |
| --- | --- | --- | --- |
| 2026 | [Agentic Real2Sim: Physics-based World Modeling with Vision-Language Agents](https://arxiv.org/abs/2607.19190) | [Project](https://agentic-real2sim.github.io) | [Code](https://github.com/agentic-real2sim/agentic_real2sim) |
| 2026 | [GS-Agent: Creating 4D Physical Worlds With Generative Simulation](https://arxiv.org/abs/2607.21522) | [Project](https://umass-embodied-agi.github.io/gs-agent/) | — |
| 2026 | [i-PhysGaussian: Implicit Physical Simulation for 3D Gaussian Splatting](https://arxiv.org/abs/2602.17117) | — | — |
| 2026 | [PhysAgent: Reflective Agentic Physics Control for Physically Plausible Video Generation](https://arxiv.org/abs/2607.16355) | [Project](https://iapple233.github.io/PhysAgent) | [Code](https://github.com/IApple233/PhysAgent) |
| 2024 | [DreamPhysics: Learning Physics-Based 3D Dynamics with Video Diffusion Priors](https://arxiv.org/abs/2406.01476) | — | [Code](https://github.com/tyhuang0428/DreamPhysics) |
| 2024 | [PhysGen: Rigid-Body Physics-Grounded Image-to-Video Generation](https://arxiv.org/abs/2409.18964) | [Project](https://stevenlsw.github.io/physgen/) | [Code](https://github.com/stevenlsw/physgen) |
| 2023 | [PhysGaussian: Physics-Integrated 3D Gaussians for Generative Dynamics](https://arxiv.org/abs/2311.12198) | [Project](https://xpandora.github.io/PhysGaussian/) | [Code](https://github.com/XPandora/PhysGaussian) |
| 2019 | [DiffTaichi: Differentiable Programming for Physical Simulation](https://arxiv.org/abs/1910.00935) | — | [Code](https://github.com/taichi-dev/difftaichi) |

[Back to topics](#browse-by-topic)

### Film production

Blocking, cutscenes and virtual production in 3D engines.

| Year | Paper | Project | Code & resources |
| --- | --- | --- | --- |
| 2026 | [Cinematize from Unreal: Agentic Choreography for Controllable World Simulation](https://arxiv.org/abs/2610.38468) | — | — |
| 2026 | [Cutscene Agent: An LLM Agent Framework for Automated 3D Cutscene Generation](https://arxiv.org/abs/2604.25318) | [Project](https://kuaishou-gamemind.github.io/cutscene_agent) | [Code](https://github.com/KuaishouGameMind/cutscene_agent) |
| 2026 | [Mind-of-Director: Multi-modal Agent-Driven Film Previsualization via Collaborative Decision-Making](https://arxiv.org/abs/2603.14790) | [Project](https://pharlency.github.io/Mind-of-Director) | [Code](https://github.com/pharlency/Mind-of-Director) |
| 2025 | [FilmAgent: A Multi-Agent Framework for End-to-End Film Automation in Virtual 3D Spaces](https://arxiv.org/abs/2501.12909) | [Project](https://filmagent.github.io/) | [Code](https://github.com/HITsz-TMG/VideoClaw/tree/main/FilmAgent) |

[Back to topics](#browse-by-topic)

### Camera and composition

Viewpoints, camera paths, framing and motion preferences.

| Year | Paper | Project | Code & resources |
| --- | --- | --- | --- |
| 2026 | [CinemaTraj: Composing Atomic Camera Trajectories for 3D Scenes with LLM Agents](https://arxiv.org/abs/2607.26910) | [Project](https://cinematraj.github.io/) | [Code](https://github.com/Pangolin112/CinemaTraj) |
| 2026 | [FilmFlow: Agentic System for 3D Virtual Film Cinematography](https://arxiv.org/abs/2610.30753) | [Project](https://visionary-laboratory.github.io/Filmflow) | — |
| 2026 | [Unveiling the Value of Motion for Cinematic Camera Trajectories](https://arxiv.org/abs/2609.38683) | [Project](https://jia1018.github.io/CineGEN) | [Code](https://github.com/Jia1018/CineGEN) |
| 2026 | [VERTIGO: Visual Preference Optimization for Cinematic Camera Trajectory Generation](https://arxiv.org/abs/2604.02467) | — | [Code](https://github.com/YuiLu/VERTIGO) |
| 2025 | [Pulp Motion: Framing-aware multimodal camera and human motion generation](https://arxiv.org/abs/2510.05097) | [Project](https://www.lix.polytechnique.fr/vista/projects/2025_pulpmotion_courant/) | [Code](https://github.com/robincourant/pulp-motion) |
| 2024 | [ChatCam: Empowering Camera Control through Conversational AI](https://arxiv.org/abs/2409.17331) | — | [Code](https://github.com/DarlingHang/ChatCam) |

[Back to topics](#browse-by-topic)

### Materials and lighting

Shader programs, material graphs, lighting design and inverse rendering.

| Year | Paper | Project | Code & resources |
| --- | --- | --- | --- |
| 2026 | [Reflecting Process Expertise in Procedural Material Generation](https://arxiv.org/abs/2607.13318) | [Project](https://materialapprentice.github.io) | [Code](https://github.com/KunalMGupta/material-apprentice) |
| 2026 | [ShadAR: LLM-driven shader generation to transform visual perception in Augmented Reality](https://arxiv.org/abs/2602.17481) | — | — |
| 2026 | [ShaderAgent: Self-Evolving Agentic Procedural Material Generation](https://github.com/VAST-AI-Research/ShaderAgent/releases/latest/download/ShaderAgent.pdf) | — | [Code](https://github.com/VAST-AI-Research/ShaderAgent) |
| 2026 | [ViDS: Video Diffusion Shader using 3D Face Tracking](https://arxiv.org/abs/2607.24124) | [Project](https://fusheng-ji.github.io/ViDS/) | — |
| 2025 | [AI Co-Artist: A LLM-Powered Framework for Interactive GLSL Shader Animation Evolution](https://arxiv.org/abs/2512.08951) | — | — |
| 2025 | [Evaluating Language Models for Computer Graphics Code Completion](https://conf.researchr.org/details/icse-2025/llm4code-2025-papers/13/Evaluating-Language-Models-for-Computer-Graphics-Code-Completion) | [Project](https://huggingface.co/spaces/Vipitis/shadermatch) | [Eval](https://github.com/Vipitis/shadertoys-dataset) |
| 2025 | [MultiMat: Multimodal Program Synthesis for Procedural Materials using Large Multimodal Models](https://arxiv.org/abs/2509.22151) | — | — |
| 2025 | [VLMaterial: Procedural Material Generation with Large Vision-Language Models](https://arxiv.org/abs/2501.18623) | [Project](https://eth-cdl.github.io/publications/2025/VLMaterial) | [Code](https://github.com/mit-gfx/VLMaterial) |
| 2024 | [Procedural Material Generation with Reinforcement Learning](https://dspace.mit.edu/entities/publication/03ab8085-91e2-42bc-8fb2-a0120d8313f3) | [Project](https://research.adobe.com/publication/procedural-material-generation-with-reinforcement-learning/) | [Code](https://github.com/adobe-research/ProcMatRL) |
| 2024 | [TexPro: Text-guided PBR Texturing with Procedural Material Modeling](https://arxiv.org/abs/2410.15891) | — | — |
| 2023 | [Generating Procedural Materials from Text or Image Prompts](https://arxiv.org/abs/2304.13172) | — | — |
| 2023 | [View-Independent Adjoint Light Tracing for Lighting Design Optimization](https://arxiv.org/abs/2310.02043) | [Project](https://fknfilewalker.github.io/publications/2024_tog_adjoint_light_tracing) | [Repo](https://github.com/fknfilewalker/adjoint-light-tracing) |
| 2022 | [MatFormer: A Generative Model for Procedural Materials](https://arxiv.org/abs/2207.01044) | — | — |
| 2019 | [LightGuider: Guiding Interactive Lighting Design using Suggestions, Provenance, and Quality Visualization](https://arxiv.org/abs/1907.08553) | — | — |

[Back to topics](#browse-by-topic)

### Generative rendering

Improving appearance from geometric buffers, proxies and engine output.

| Year | Paper | Project | Code & resources |
| --- | --- | --- | --- |
| 2026 | [AnyGameRenderer: Entity-Consistent Generative Rendering Across Games and an Entity-Level Benchmark](https://arxiv.org/abs/2610.31466) | [Project](https://alaya-lab.github.io/AnyGameRenderer) | [Code](https://github.com/AlayaLab/AnyGameRenderer) |
| 2026 | [Coarse-to-Real: Generative Rendering for Populated Dynamic Scenes](https://arxiv.org/abs/2601.22301) | [Project](https://gonzalognogales.github.io/coarse2real/) | [Code](https://github.com/GonzaloGNogales/coarse2real) |
| 2026 | [ContextRenderer: Dynamic-Context Video Generation for Interactive Game Worlds](https://arxiv.org/abs/2611.25838) | [Project](https://rainzor.github.io/contextrenderer/) | [Code](https://github.com/Rainzor/ContextRenderer) |
| 2026 | [EdenLive: Real-Time Generative Rendering from Any Visual Reference](https://arxiv.org/abs/2612.11880) | [Project](https://vast-eden.ai/?p=edenlive) | — |
| 2026 | [FlashRender: Few-Step Generative Rendering via Camera-Controlled Video MeanFlow](https://arxiv.org/abs/2609.03563) | [Project](https://byeongjun-park.github.io/FlashRender/) | [Code](https://github.com/byeongjun-park/FlashRender) |
| 2026 | [GeRM: A Generative Rendering Model From Physically Realistic to Photorealistic](https://arxiv.org/abs/2604.09304) | — | — |
| 2026 | [GO-Renderer: Generative Object Rendering with 3D-aware Controllable Video Diffusion Models](https://arxiv.org/abs/2603.23246) | [Project](https://igl-hkust.github.io/GO-Renderer) | [Code](https://github.com/IGL-HKUST/GO-Renderer) |
| 2026 | [NeuRender: Photorealistic Generative Rendering from Engine Signals](https://arxiv.org/abs/2612.31579) | — | — |
| 2026 | [Object Anchor:Scaling Instance-Centric Generative Video Rendering](https://arxiv.org/abs/2612.14777) | [Project](https://genuxtech.com/research/object-anchor/) | [Code](https://github.com/GenuX-Tech/ObjectAnchor) |
| 2026 | [PlayRender: Streaming Neural Rendering for Interactive Worlds](https://arxiv.org/abs/2611.38025) | — | — |
| 2026 | [RGBX-Next: Towards Realistic Generative Rendering from G-Buffers](https://arxiv.org/abs/2608.13929) | [Project](https://zheng95z.github.io/publications/rgbxnext26.html) | — |
| 2026 | [Video Models as Native 4D Renderers: World-Grounded Conditioning from Animated Mesh](https://arxiv.org/abs/2608.00094) | — | — |
| 2025 | [TC-Light: Temporally Coherent Generative Rendering for Realistic World Transfer](https://arxiv.org/abs/2506.18904) | [Project](https://dekuliutesla.github.io/tclight/) | [Code](https://github.com/Linketic/TC-Light) |
| 2023 | [Generative Rendering: Controllable 4D-Guided Video Generation with 2D Diffusion Models](https://arxiv.org/abs/2312.01409) | [Project](https://primecai.github.io/generative_rendering/) | — |

[Back to topics](#browse-by-topic)

## Further reading

### Surveys

Broader reviews of agent workflows and generative rendering.

| Year | Paper | Project | Code & resources |
| --- | --- | --- | --- |
| 2026 | [Video Generation Meets Agent Harness: Agentic Video Generation, Agentic World Modeling and Recursive Self-Improvement](https://arxiv.org/abs/2610.40191) | [Project](https://agentic-videogen.github.io/) | [List](https://github.com/agentic-videogen/awesome-agentic-videogen) |
| 2026 | [Video Models as Generative Renderers: Foundations, Interfaces, Systems, and Beyond](https://arxiv.org/abs/2612.02428) | [Project](https://genrender-hub.github.io/) | [List](https://github.com/GenRender-Hub/Awesome-Generative-Renderers) |

[Back to topics](#browse-by-topic)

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
