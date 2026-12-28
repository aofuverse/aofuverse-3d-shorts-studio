# AOFUVERSE | 3D Shorts Studio
## English Quick Start — review edition
**Your first faceless cartoon, one small step at a time.**

This is an AI coding-agent skill and source-template bundle, not a standalone video editor. It helps an AI agent plan, build, preview and render original vertical cartoon videos. You don't need to hand-write every line of code, but you do need a computer or suitable cloud development environment, an AI coding agent and the rendering tools below.

**Current package status:** start with the 2D-in-3D mini studio. The blocky 3D and Cartoon 3D Toon workflows need additional setup or assets; see page 4. This guide is based on the files supplied on 25 December 2026. A clean dependency installation and the built-in checks were verified on 25 December 2026 after generating the missing sound effects. A final still/video render could not be verified in the test environment.

## 01 | Get ready
1. Extract the ZIP. Keep the entire `aofuverse-3d-shorts-studio` folder together; do not copy only `SKILL.md`.
2. Install one AI coding agent that can access your project files and run a terminal. OpenCode is an option; Claude Code or Codex can also work with an explicit prompt to read this folder. Agents and their model providers may have separate limits or fees.
3. Install Node.js LTS (with npm), Python 3 and FFmpeg. Use an available browser compatible with Remotion. Close and reopen the terminal after installation.

Official download links: [Node.js](https://nodejs.org/en/download/), [Python](https://www.python.org/downloads/), [FFmpeg](https://ffmpeg.org/download.html), [OpenCode](https://opencode.ai/docs/).

Check installation in your terminal:

```text
node --version
npm --version
python3 --version
ffmpeg -version
```
On Windows, use `py -3 --version` if `python3` is unavailable. If a command is not found, ask your coding agent to help install the relevant tool for your operating system; do not approve unrelated system changes.

## 02 | Open the studio with an AI agent
Open a terminal inside the extracted **aofuverse-3d-shorts-studio** folder. Launch your chosen coding agent there (for OpenCode, run `opencode` once installed; other agents have their own launch steps). Tell the agent to read the root `SKILL.md` and the chosen style's `SKILL.md`.

Copy this prompt into your agent:

```text
Read SKILL.md in this folder and inspect the bundled files. I'm a beginner.
Use the Ricks-Clips 2D-in-3D workflow. First check the required tools and dependencies.
Make a tiny original English cartoon about a forgetful shopkeeper, for a vertical short.
Start with a still and a short silent preview, not a full render. Keep the original
files unchanged; make a new story folder. Do not copy another creator's characters,
recordings, scripts, or shots. Ask before installing paid services or uploading files.
Show me the output location and explain any errors in plain English.
```

If the agent does not automatically recognize an installed skill, that is fine. Reading the actual files by path is the simplest approach. Never paste API keys into a public chat, a source file or your ZIP.

## 03 | Test the mini studio
The 2D-in-3D implementation is in `styles/ricks-clips/code/`. It contains a TypeScript / Three.js / Remotion project with the example composition, scene templates, camera controls, characters, sets and checkers. The default `01_example` has no voiceover or music bed. The example sound effects must be generated locally before running the checks.

Open a terminal in the root folder. Have your coding agent create and activate a Python 3 virtual environment, then run these commands one at a time. Allow npm to install dependencies only after reviewing the request.

```text
cd styles/ricks-clips/code
npm install
python -m pip install numpy scipy
npm run sfx
npm run gates
npm run still
npm run studio
```

The SFX command generates 25 sound-effect files locally in `public/sfx/`. If it cannot find `python3` (for example, on Windows), use `python src/engine/tools/sfx_synth.py public/sfx` in the activated environment instead.

The still is documented as `out/still.png`. Studio opens an interactive preview; select the `Preview` composition (540 x 960) to inspect your scene. Run `npm run preview` when the still and checks pass; it is documented as writing `out/preview_lite.mp4`. A missing asset or dependency should be resolved before trying a full render.

If audio references stop the sample from rendering, ask the agent to make a separate silent preview copy with the SFX cues disabled. Do not overwrite the bundled example. The full-resolution composition is `Video` (1080 x 1920, 30 fps). When your own story is working, ask the agent to render that composition and locate the exported MP4.

## 04 | Make your own short
Choose one idea, one hook, one main character, one interesting payoff. For a first video, aim for 5–10 seconds. Your agent can copy `src/videos/01_example/` into a new story folder and adapt the timeline, staging, camera, set and look files. The mini studio selects a story from `VIDEO`; ask your agent to choose the new folder when rendering. Start with the Lite look. Check faces, captions, camera cuts, and clipping before exporting. Record your own voiceover when you are ready, or use a voice service you are authorized to use. The `02_mritak` example needs a voice file that is not included; its `set.tsx` refers to `public/viraj/voice.wav`.

For low-RAM devices: preview at 540 x 960 first. A cloud GPU can help with larger renders, but availability and configuration vary. Do not assume rendering is free or instantaneous; the root skill includes Colab guidance that still needs a compatible project and dependencies.

## 05 | What each workflow includes
| Style | Included | How to approach it |
|---|---|---|
| 2D-in-3D mini studio | Remotion project, examples, reusable rigs, sets and checkers | Start here. Test one still and preview before modifying a new story. |
| Blocky 3D | `styles/roblox/` skill, HTML template and `build.py` | The builder references the absent root `kit/` folder (`anim` and `setup.sh`). It is not directly runnable as supplied. |
| Cartoon 3D Toon | Skill instructions and bridge story source templates | Requires a separately configured Remotion project and additional media/assets. Its private reference images are for study, not redistribution or publishing. |

The shared `assets/` folder includes face and lighting presets, plus placeholders for new modular characters, props and environments. It is not a complete pre-built asset library for every story.

## 06 | When something goes wrong
- **Command not found:** check the installation and reopen your terminal.
- **npm error:** copy the exact error to your coding agent. Do not delete the whole project or blindly change dependencies.
- **Black/blank render:** inspect a still first; ask the agent to check browser/WebGL and scene dependencies.
- **Missing audio:** run the sound-effect generation step above for the example, use an authorized voice file, or keep a silent preview. Add audio only after visual checks.
- **Low memory/heat:** use the Preview composition, keep concurrency low, and move heavier work to a suitable cloud environment.

**Use original characters, scripts and visuals.** Respect third-party licenses and provider terms, keep keys private, and avoid uploading reference material you do not have permission to distribute. Voice providers, AI models and GPU services are separate from this package and may have fees or availability limits. No promise of views, monetization or automatic viral results is made.

**Next:** save your first preview MP4, watch it on your phone, and make one small improvement before your next video.
