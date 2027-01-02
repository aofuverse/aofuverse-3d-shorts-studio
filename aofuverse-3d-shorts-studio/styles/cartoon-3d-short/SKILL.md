---
name: cartoon-3d-short
description: Create rounded, fully modeled Three.js cartoon characters for vertical comedy shorts. Use for Cartoon 3D Toon, the rounded 3D style, expressive dialogue, Tamil comedy, physical prop gags and motivated reaction shots. Includes twelve facial poses, speaker-specific mouth cues and a shot review workflow.
---

# Cartoon 3D Toon · Rounded characters

Use this for style 3. Build the cast, eyes, hair, hands and clothes as lit meshes with real depth. A three-quarter view, a profile and an overhead insert must show the same person. The bridge examples in this folder document an older flat-card technique. Use them only for an explicit legacy request. Keep the rounded implementation local to this style.

## Stage the joke

1. Establish the object, the character's secret and the moment the other person discovers it. Let the viewer see the mistake before the character realizes it.
2. Confirm dialogue, language and screen text. Use natural spoken Tamil for Aofuverse comedy. Keep the frame free of captions and bleeps. Reuse approved recordings and character assets. Get consent before paid generation.
3. Trim only the padding around each voice take. Save its exact start sample, speaker and mouth cues. Build the cut around real delivery. Keep speech at native speed.
4. Plan on one timeline in seconds. Derive camera, body, hands, expression, SFX and frames from it. If retiming a gesture, leave the speech clock alone. Sample frame f at (f + 0.5) / fps. Scrubbing backwards must reproduce the same pose.
5. Approve stills of the opening, the grip, the realization and the payoff before rendering. Test the transitions with a short preview when authorized.

## Build a recognizable cast

Use the following proportions as a starting rig in Three.js world units. Ellipsoid dimensions are **radii**. Keep local origins stable for costume swaps.

| Part | Construction |
| --- | --- |
| Upper body | Put the torso pivot at y 1.22 over a counter at y 0.73. Round torso radii 0.347, 0.538, 0.240. Neck radius 0.15. Place shoulders at x ±0.205 and y 0.258 relative to the torso. |
| Head | Child of torso at y 0.804. Radii 0.385, 0.429, 0.360. Add ears at x ±0.38 and a small projecting nose. For a pair start at world x ±0.436. Check hair clearance during the lean. |
| Eyes | Local centers (±0.139, 0.003, 0.325). Turn each out by ±0.36 radians. Warm ivory sclera, radius 0.096 across, dark iris up to 0.048, smaller pupil and a pin highlight. Follow the lids with the iris. |
| Hair | Dark fitted cap, temples and five overlapping tapered locks swept at different angles. Trace two or three narrow highlights along each lock. For tied hair add a bun, parting, jasmine and small earrings. Check silhouette against the background. |
| Wardrobe | A teal shirt with collar, placket, buttons and stitched pocket contrasts with a crimson sari, raised gold borders, pleats, necklace, bindi and wrist bangles. Put details on the curved surfaces. Keep a stable palette and silhouette per person. |
| Hands | Sleeve radius 0.098, forearm 0.066, palm radii 0.069, 0.062, 0.066. Four curved fingers of radius 0.019 with rounded tips and a separate opposing thumb of radius 0.029. Parent fingers to a wrist pivot. |

Build the geometry once in a reusable actor factory. Expose torso, neck, head, brows, eyes, mouth, shoulders, elbows, wrists and finger joints. Share immutable materials and geometry. Keep pose state per actor. Use a waist-up rig only when the camera conceals the lower body.

## Play the reaction

These are the twelve rounded face poses. Copy the module into the style-specific project. Values are eye half-height, brow slope, mouth corner lift, resting jaw, head roll in radians and vertical pupil offset. Positive brow slope raises the inner corners when mirrored across the face.

```js
export const emotions = {
  happy: [.073,.014,.047,0,.055,.005],
  laughing: [0,.01,.048,.064,-.12,0],
  suspicious: [.052,-.025,.003,0,.125,.004],
  angry: [.075,-.056,-.022,.014,-.06,0],
  surprised: [.124,.012,0,.055,.04,.003],
  caught: [.119,.04,-.017,0,-.076,-.047],
  embarrassed: [.061,.031,.018,0,-.143,-.029],
  smug: [.046,-.008,.03,0,.09,.012],
  sad: [.072,.054,-.035,0,.065,-.03],
  crying: [0,.057,-.025,.046,.04,0],
  confused: [.09,.012,-.008,.012,.2,.02],
  relieved: [0,.002,.034,0,-.05,0]
}

export function blendFace(from, to, elapsed, duration = 0.21) {
  const t = Math.min(1, Math.max(0, elapsed / duration))
  const u = (1 - Math.cos(Math.PI * t)) / 2
  return emotions[from].map((v, i) => v + (emotions[to][i] - v) * u)
}

// Cues use absolute seconds and speaker IDs. Measure energy per voice stem.
const jaws = {A:0, B:.022, C:.044, D:.066, E:.041, F:.026, G:.021, H:.035, X:0}
export function mouthAt(time, speaker, cues, energy, fps = 30) {
  function sample(t) {
    const cue = cues.find(c => c.speaker === speaker && c.start <= t && t < c.end)
    const level = Math.min(1, energy[Math.floor(t * fps)] ?? 0)
    const shape = cue?.shape ?? 'X'
    return {shape, active: !!cue, jaw: level > .018 ? jaws[shape] * (.49 + .68 * level) : 0}
  }
  const now = sample(time)
  if (!now.active || now.shape === 'A' || now.shape === 'X') return now
  const before = sample(time - .032), after = sample(time + .032)
  return {...now, jaw:.62 * now.jaw + .19 * (before.jaw + after.jaw)}
}
```

- Let eyes lead the head by a few frames. On an accidental confession, glance toward the listener, snap down to the still-closed prop, widen the eyes, lift one brow, close the mouth and drop the shoulders. Hold the realization for roughly 0.5–0.65 seconds before the reply. Preserve that beat when shortening the cut.
- Blend facial parameters independently of camera cuts. Ease the eyelids down over about 0.1 seconds and reopen over 0.12 seconds. Offset the two actors. Avoid blinking on the revealing word. Add breathing, a swallow and weight transfer when motivated.
- Use a dark curved lip line for closure. For open speech add a mouth interior, tongue and upper teeth as needed. Start at local y −0.18 and follow the cheek surface. Narrow the half-width from 0.079 to 0.039 for E/F rounded vowels. Blend width across adjacent cues.
- Use the speaking actor's jaw while a cue is active, including explicit silence. Only use a resting pose, chewing or swallowing outside that actor's speech. Listeners react with their eyes and body.
- Inspect the actual phonetics of every take. Check closed lips at ம, ப and English m/b/p, rounding at உ and ஓ, and reopening on the following vowel. Check the two closures in “பாதிப் பாதி” individually. Correct automatic timings against the waveform. Never transplant word timings to a different recording.

## Direct hands and props

- Give each prop a single world transform, grip sockets, collision bounds and an owner. Pose the arm to the socket with a bent elbow and wrist rotation. Start with the elbow 48% along the reach, 0.165 lower and 0.093 outward. Constrain reach to arm length and move the torso when needed.
- Stage approach → touch → curl → carry → release. On transfers, use different grip heights. Close the receiver's fingers while the giver supports the weight, preserve the world pose on reparenting, then uncurl and withdraw the giver's fingers. Inspect from the side and above.
- For food, hide the bite behind hand and lips, swap to bitten geometry under occlusion, then chew and swallow. Keep the visible portion at constant scale. For a container, show lid removal, pickup, travel and placement. A rolling object hits the wall on the audible tap.
- Keep the knife handle attached to the palm before it enters frame. Make the blade meet the board, then separate the halves, rotate the cut faces up and rest the peel on a supporting surface. Track the handed piece to the receiving palm. Check the frames on both sides of every contact.

## Camera, light and rhythm

Start with a 32° vertical FOV, portrait 9:16. At these proportions try z 3.0–3.8 for faces, z 5.9–6.5 for pairs, and a high oblique view from y 3.2–3.9 for tabletop actions. Aim at the actual face or grip. Check all four edges throughout each move. Keep eyes and mouth together in reaction shots. Use a clean object insert when faces would be cut in half.

Change framing or movement about every 2–3 seconds with the action. A useful 22-second comedy structure has ten shots. Start close on the forbidden act, push toward the guilty face, follow the glance down, widen for the transfer, insert the object, reverse to the question, push toward the confession, widen for the excuse, look down at the consequence and return to the pair for the payoff. Adapt to speech. Let the final line begin during the handoff. Trim waits over a second unless they reveal something new.

Use ACES filmic tone mapping at exposure 1.03, a room environment at intensity 0.27 and soft shadows. Start with a warm key (#ffdeaf, 2.08, position −4/4/3), amber rim (#ffbd65, 4.8, 2/3/−3), cool edge (#91dfff, 0.66, −3/2/−2) and hemisphere fill (#fff2df over #8c5356, 0.43). Use glossy steel with metalness 0.96 and roughness 0.235. Build depth with tiled walls, cabinets, utensils and warm practicals. Keep high-contrast shelf edges away from the eyes.

## Finish and verify

- Use Three.js for the scene and the project's existing capture runner. On a small integrated GPU use one browser worker, WebGL acceleration and disabled GPU rasterization. Keep previews separate from final frames.
- Use sparse contact sounds, a quiet room bed and clear voices. Mix at 48 kHz. Encode with Smear or the existing encoder at 1080×1920, 30 fps, H.264 CRF 20, yuv420p, AAC, −14 LUFS and at most −1 dBTP.
- Check the mix with Bloodshot QA when available. Scan the encoded file for blanks, flashes, duplicate strips and unintended freezes. Compare each decoded line with its source for drift and log both actors' mouth poses per frame.
- Review the finished cut with rea-video and inspect shot boundaries at full speed and frame by frame. Check lip closures by eye even when audio offsets are zero. Verify readable fingers, supported props and punchline timing. Separate an approved end card from story pacing measurements.
- Deliver the review privately. Upload or publish only when the owner specifies the destination and visibility.
