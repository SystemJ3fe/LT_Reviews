# Learning Guide: how *J-elf's Xmas Quest* works

This guide walks through the code behind the game, so you can use it to learn HTML, CSS and JavaScript. It assumes you're comfortable with technical ideas but haven't written much JavaScript.

For each part you'll find **what it does**, **what it links to**, **an example from the real code** and **why we built it that way**.

Line numbers match version 5 (`index_v5-111226.html`). They will drift once you edit, so search for the function name if a link lands in the wrong place.

---

## Contents

1. [Set up a safe place to experiment](#1-set-up-a-safe-place-to-experiment)
2. [The big picture](#2-the-big-picture)
3. [HTML: the page shell](#3-html-the-page-shell)
4. [CSS: layout and the retro look](#4-css-layout-and-the-retro-look)
5. [JavaScript patterns you'll keep seeing](#5-javascript-patterns-youll-keep-seeing)
6. [`config.js`: the script of the show](#6-configjs-the-script-of-the-show)
7. [`game.js`: the engine](#7-gamejs-the-engine)
8. [`sprites.js`: drawing with rectangles](#8-spritesjs-drawing-with-rectangles)
9. [`audio.js`: making sound from maths](#9-audiojs-making-sound-from-maths)
10. [Recording the video](#10-recording-the-video)
11. [Build and test scripts](#11-build-and-test-scripts)
12. [Exercises](#12-exercises)
13. [What could be better](#13-what-could-be-better)
14. [Glossary](#14-glossary)

---

## 1. Set up a safe place to experiment

Copy the whole project folder and practise in the copy, so the Townhall version can't break:

```bash
cp -r ~/VS_Code/VS_Townhall_Project ~/townhall-practice
```

In the copy, open **`index_v3-101226.html`** in a browser, not `index.html`.

| File | What happens when you edit `js/` or `styles.css` |
|---|---|
| `index_v3-101226.html` | Save, refresh the browser, see the change. It loads the source files directly. |
| `index.html` | Nothing changes. It's a packaged copy with all the code baked in. |

**Your best learning tool is the browser console.** Press **F12**, choose **Console**, and type:

```js
game                          // the running game and all its current values
TOWNHALL_CONFIG.dialogue      // the chat script
game.jelf.x                   // where J-elf is standing
game.jelf.x = 1300            // during the street scene: jump close to the workshop
```

If something breaks, the console shows a red error with a file name and line number. Start there.

---

## 2. The big picture

```
 index.html  (the page: a canvas, a start menu, a toolbar)
     |
     |  loads, in this order:
     v
 config.js  ──>  audio.js  ──>  sprites.js  ──>  game.js
 WHAT to say     HOW it         HOW it           WHEN everything
 and show        sounds         looks            happens
     |               |              |                |
     v               v              v                v
 TOWNHALL_CONFIG   RetroAudio    PixelArt         window.game
                  (shared names that the other files use)
```

`styles.css` sits alongside and controls the page around the game.

**Why split it like this?** Each file has one job. You can reword a chat line without touching drawing code, or restyle a sprite without touching timing. This idea is called **separation of concerns**, and it applies to far bigger systems than this one.

**Why this load order?** `game.js` uses the other three, so they must exist first.

### What one frame looks like

About 60 times a second the game does this:

```
read the clock  ->  update positions and timers  ->  redraw the whole screen  ->  ask for the next frame
```

---

## 3. HTML: the page shell

**File:** [index_v3-101226.html](../index_v3-101226.html)

**What it does:** puts three things on the page: the drawing surface, the start menu and the toolbar.

```html
<canvas id="gameCanvas" width="640" height="360" tabindex="0"></canvas>
```

| Part | Meaning |
|---|---|
| `<canvas>` | A blank rectangle that JavaScript can paint on. |
| `id="gameCanvas"` | A unique name, so code can find it. |
| `width="640" height="360"` | The drawing grid. Small on purpose: it's then scaled up to look chunky. |
| `tabindex="0"` | Lets the canvas receive keyboard focus. |

**Buttons call JavaScript functions:**

```html
<button class="btn" type="button" onclick="launchGame('auto')">▶ 1P Story</button>
```

`onclick` runs when clicked. `launchGame` is defined in the small script at the bottom of the same file, which then calls `window.game.startGame(mode)` in `game.js`.

**The game talks back to the page** using "callback" functions that the page defines and the game calls:

```js
window.onStartModalVisibility = function (visible) {
  if (!startOverlay) return;
  startOverlay.classList.toggle("hidden", !visible);
};
```

**Why:** the game never needs to know how the menu is built. It just says "show the menu" or "hide it", and the page decides what that means.

**Why is the menu HTML but the game is canvas?** Real buttons get mouse hover, clicks and keyboard behaviour for free. A canvas gives you full pixel control but nothing for free.

---

## 4. CSS: layout and the retro look

**File:** [styles.css](../styles.css)

### Keeping a 16:9 stage on any screen

```css
.stage-wrapper {
  position: relative;
  width: min(96vw, calc((100vh - 68px) * 16 / 9));
  aspect-ratio: 16 / 9;
}
```

- `vw` and `vh` are percentages of the window's width and height.
- `min(a, b)` picks whichever is smaller, so the stage never overflows sideways or downwards.
- `68px` leaves room for the toolbar.

### Crisp pixels

```css
canvas#gameCanvas {
  image-rendering: pixelated;
}
```

**Why:** the browser normally smooths an image when it enlarges it. `pixelated` stops that, so 640×360 scales up with sharp edges.

### One class that hides everything

```css
body.clean-capture .toolbar {
  display: none;
}
```

When you press **H**, JavaScript adds the class `clean-capture` to `<body>`, and CSS does the rest.

**Why:** it's tidier to flip one class than to hide each item from code.

### Animation without JavaScript

```css
.nes-push-start { animation: nesBlink 0.9s steps(2, start) infinite; }

@keyframes nesBlink {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.2; }
}
```

`steps(2, start)` makes it jump between states instead of fading, which suits an 8-bit feel.

---

## 5. JavaScript patterns you'll keep seeing

| Pattern | Example | What it means |
|---|---|---|
| Constant / variable | `const s = 2;` / `let moving = false;` | `const` can't be reassigned. `let` can. |
| Object | `{ x: 84, y: 296, facing: 1 }` | Named values grouped together. |
| Array | `["C5", "E5", "G5", "C6"]` | An ordered list. The first item is number 0. |
| Arrow function | `(t) => this.loop(t)` | A short way to write a function. |
| Template string | `` `XP ${score}` `` | Text with values dropped into it. |
| Conditional (ternary) | `type === "kick" ? 0.30 : 0.24` | "If kick, 0.30, otherwise 0.24." |
| Fallback value | `step.pauseAfterMs \|\| 1200` | Use 1200 if nothing was set. |
| Destructuring | `const { facing = 1 } = state;` | Pull a value out of an object, with a default. |
| Class | `class TownhallGame { ... }` | A blueprint. `new TownhallGame(canvas)` builds one. |
| `this` | `this.mode` | "The object I belong to." |
| Remainder | `(frame + 1) % 4` | Counts 0, 1, 2, 3, 0, 1... Used for all the animation loops. |

### The wrapper at the top of every file

```js
(function () {
  const PixelArt = window.PixelArt;
  // ...everything else...
})();
```

This is an **IIFE** (immediately invoked function expression): a function that runs as soon as it's defined. Anything declared inside stays private to that file. To share something, the file attaches it to `window`.

**Why: this fixed a real bug in this project.** Files loaded with plain `<script>` tags share one set of top-level names. Two files both declared `PixelArt`, and the game failed to start with `SyntaxError: Identifier 'PixelArt' has already been declared`. Wrapping each file solved it.

**Why not use modern `import` / `export`?** Browsers block ES modules when you open a page by double-clicking it (a `file://` address). This game has to run that way on a work PC.

---

## 6. `config.js`: the script of the show

**File:** [js/config.js](../js/config.js)

**What it does:** holds the words and timings. It contains no logic.

**Links to:** `game.js` reads `window.TOWNHALL_CONFIG` to decide what happens next.

### An achievement

```js
{
  chatText: "I audited our Liquid middleware templates & 6+ integrations, logging 263 findings with a remediation pack.",
  title: "Middleware Code Review: 263 Findings",
  detail: "Audited Liquid templates & 6+ system integrations, delivering a prioritised remediation pack."
}
```

`chatText` is what J-elf types. `title` and `detail` appear on the Quest Complete card.

### A chat step

```js
{
  speaker: "santa",
  text: "Ho Ho Ho - I haven't seen you here before, are you new to the team?",
  mood: "happy",
  santaMood: "laugh",
  typingDelayMs: 1100,
  pauseAfterMs: 3600
}
```

| Field | Effect |
|---|---|
| `speaker` | `"jelf"`, `"santa"`, or `"quests"` (runs the achievement sequence). |
| `mood` / `santaMood` | Which face each character shows. |
| `typingDelayMs` | How long "Santa is typing..." shows. 1000 ms = 1 second. |
| `pauseAfterMs` | Reading time before the next step. |
| `italic`, `punchline`, `silenceMusic` | Special effects for particular lines. |

**Why keep content as data?** When you cut the achievements from 8 to 4, we only removed four items from a list. No code changed, because the game asks the list how long it is:

```js
if (idx >= list.length) {
```

This is called **data-driven design**.

---

## 7. `game.js`: the engine

**File:** [js/game.js](../js/game.js). Everything lives in one class, `TownhallGame`.

**Links to:** reads `TOWNHALL_CONFIG`, calls `PixelArt` to draw and `RetroAudio` to make sound, and reports back to the page through the `window.on...` callbacks.

### 7.1 Starting up ([line 1466](../js/game.js#L1466))

```js
if (document.readyState === "loading") {
  window.addEventListener("DOMContentLoaded", bootTownhallGame);
} else {
  bootTownhallGame();
}
```

**Why:** code can't find the canvas before the page has been read. This waits if necessary.

### 7.2 The game loop ([`loop`, line 266](../js/game.js#L266))

```js
loop(now) {
  const dt = Math.min(0.05, (now - this.lastTime) / 1000);
  this.lastTime = now;
  // ...update the current scene...
  this.render();
  requestAnimationFrame((t) => this.loop(t));
}
```

- `requestAnimationFrame` asks the browser to call `loop` again before the next screen refresh.
- `dt` ("delta time") is the number of seconds since the last frame.

**Why `dt`?** Movement is written as `speed × dt`:

```js
j.x += walkSpeed * dt;
```

So J-elf walks 105 pixels per second on a fast PC or a slow one. Without `dt`, a 120 Hz screen would run the game twice as fast.

**Why cap it at 0.05?** If you switch browser tabs and come back, the gap could be 30 seconds. The cap stops J-elf teleporting.

### 7.3 Scenes: the top-level state machine

```
title  ->  street  ->  transition  ->  workshop  ->  outro
  ^                                                    |
  └────────────────────  press R  ─────────────────────┘
```

`this.scene` holds one of those words, and both `loop` and `render` branch on it.

**Why:** at any moment the game is in exactly one scene, so the street's rules can't interfere with the chat's rules.

### 7.4 Keyboard input ([`bindInputs`, line 119](../js/game.js#L119))

```js
const wasPressed = this.keys[code];
this.keys[code] = true;
if (wasPressed) return; // ignore key-repeat for one-shot actions
```

There are two kinds of input here:

- **Held keys** (walking): `this.keys` remembers what's down, and every frame checks it.
- **Single presses** (punch, chat): handled once, at the moment of the press.

### 7.5 The street ([`updateStreet`, line 307](../js/game.js#L307))

**Auto mode finds the enemy ahead:**

```js
const targetEnemy = this.enemies.find(
  (e) => e.state !== "ko" && e.state !== "gone" && e.x - j.x < 46 && e.x - j.x > -20
);
```

`.find` returns the first item that passes the test, or nothing.

**Hit detection** ([`triggerJelfAttack`, line 456](../js/game.js#L456)):

```js
const reachX = j.x + j.facing * 42;
if (Math.abs(e.x - reachX) < 46 && Math.abs(e.y - j.y) < 36) {
```

"Is the enemy close to where my fist is, and in roughly the same lane?" `j.facing` is `1` (right) or `-1` (left), so one line handles both directions.

**The camera** is only a number that gets subtracted from positions when drawing:

```js
const targetCam = Math.max(0, Math.min(1600 - this.W, j.x - 210));
this.cameraX += (targetCam - this.cameraX) * Math.min(1, dt * 8);
```

The first line keeps the camera inside the 1600-pixel street. The second moves it part of the way each frame, which gives a smooth follow instead of a jerky one.

### 7.6 The chat: a second state machine

This is the most useful pattern in the project. `this.chatPhase` records what the chat is doing right now.

**A J-elf line:**

```
jelf_typing  ->  jelf_sending  ->  pause_after  ->  next step
```

**A Santa line:**

```
santa_typing  ->  line appears  ->  pause_after  ->  next step
```

**One achievement:**

```
jelf_typing -> jelf_sending -> quest_post_chat_pause -> santa_nicelist -> quest_card
```

In Arcade mode the machine also stops at `waiting_space` or `waiting_quest_space` until you press Space.

Each phase counts a timer down, then moves on:

```js
} else if (this.chatPhase === "jelf_sending") {
  this.phaseTimer -= dt;
  if (this.phaseTimer <= 0) {
    this.sendCurrentJelfDraft();
  }
}
```

**Why not use `setTimeout` for the delays?** A chain of timeouts is hard to cancel, skip or inspect. Here, pressing Space only has to look at `chatPhase` and jump forward (see [`handleWorkshopSpacebar`, line 545](../js/game.js#L545)). It also lets the test script run the whole show in a few seconds by feeding in fake time.

### 7.7 The typewriter effect

```js
this.typeCharTimer -= dt * speedMult;
if (this.typeCharTimer <= 0) {
  if (this.inputDraft.length < this.inputTarget.length) {
    const nextChar = this.inputTarget[this.inputDraft.length];
    this.inputDraft += nextChar;
```

`inputTarget` is the whole sentence and `inputDraft` is what's been typed so far. Each time the timer runs out, one more character is added. Punctuation waits longer (0.135 s) than letters (about 0.05 s), so it reads like a person typing.

### 7.8 Drawing order ([`render`, line 977](../js/game.js#L977))

Canvas works like paint: whatever you draw last sits on top. So the workshop is drawn back to front:

```
room -> Santa -> J-elf -> speech bubble -> top bar -> chat window -> pop-up card
```

On the street, characters are sorted by their `y` position first, so whoever is lower on screen appears in front:

```js
renderList.sort((a, b) => a.y - b.y);
renderList.forEach((item) => item.draw());
```

---

## 8. `sprites.js`: drawing with rectangles

**File:** [js/sprites.js](../js/sprites.js)

**What it does:** draws every character and background in code. There are no image files.

**Links to:** `game.js` calls functions such as `PixelArt.drawJelf(...)`.

**Why no images?** The game stays a single file, works offline, and avoids a browser security rule: drawing an image from elsewhere "taints" the canvas, which blocks video export.

### 8.1 One building block ([line 8](../js/sprites.js#L8))

```js
rect(ctx, x, y, w, h, color) {
  ctx.fillStyle = color;
  ctx.fillRect(Math.round(x), Math.round(y), Math.round(w), Math.round(h));
}
```

`ctx` is the canvas "context", the object that does the painting. `x` counts from the left and `y` counts **from the top**, so bigger `y` means lower down. `Math.round` keeps edges on whole pixels, so nothing looks blurry.

### 8.2 A helper that makes sprites readable ([`drawJelf`, line 66](../js/sprites.js#L66))

```js
ctx.save();
ctx.translate(Math.round(x), Math.round(y));
const s = 2;
const p = (px, py, pw, ph, col) => this.rect(ctx, px * s, py * s, pw * s, ph * s, col);

p(-6 + ox, -16 + oy, 13, 8, "#2b9348");   // green tunic
```

- `translate` moves the zero point to J-elf's feet, so every part is placed relative to him. Negative `y` is above his feet.
- `p` draws at double size, giving the chunky look.
- `ox` and `oy` are small offsets that make him bob or dance.
- `save` and `restore` undo the move, so it doesn't affect the next thing drawn.

**Turning round** is one line, which mirrors the whole drawing:

```js
ctx.scale(facing, 1);
```

### 8.3 Animation

An animation is a choice of rectangles based on a frame number:

```js
const step = animFrame % 4;
const lOff = step === 0 ? -3 : step === 2 ? 3 : 0;
const rOff = -lOff;
```

The legs move in opposite directions on a four-step cycle.

### 8.4 Word wrap ([line 42](../js/sprites.js#L42))

Canvas has no automatic text wrapping, so `wrapText` adds one word at a time and uses `ctx.measureText` to check whether the line is still short enough.

### 8.5 Parallax ([`drawStreetScene`, line 572](../js/sprites.js#L572))

```js
this.rect(ctx, 530 - cameraX * 0.05, 28, 26, 26, "#fff3b0");   // moon
const mx = m * 220 - (cameraX * 0.22) % 220;                   // mountains
```

The moon moves at 5% of camera speed and the mountains at 22%. Far things moving slower creates a sense of depth.

---

## 9. `audio.js`: making sound from maths

**File:** [js/audio.js](../js/audio.js)

**What it does:** generates all music and sound effects with the browser's **Web Audio API**. There are no sound files.

**Links to:** `game.js` calls `RetroAudio.playPunch()`, `startTheme("workshop")` and so on.

### 9.1 A single beep ([`playTone`, line 77](../js/audio.js#L77))

Web Audio works like plugging cables between boxes:

```
oscillator (makes the wave)  ->  gain (volume)  ->  master volume  ->  speakers
```

```js
const osc = this.ctx.createOscillator();
const gain = this.ctx.createGain();
osc.type = type;                                  // "square", "triangle", "sawtooth"
osc.frequency.setValueAtTime(freq, t0);
gain.gain.setValueAtTime(0.0001, t0);
gain.gain.linearRampToValueAtTime(volume, t0 + 0.008);
gain.gain.exponentialRampToValueAtTime(0.0001, t0 + duration);
osc.connect(gain);
gain.connect(this.masterGain);
osc.start(t0);
```

The volume rises very quickly and then fades. Without that, each note would start and stop with a click.

**Why square and triangle waves?** The original NES made them in hardware, so they sound "8-bit".

### 9.2 Turning note names into pitches ([`noteToFreq`, line 62](../js/audio.js#L62))

```js
const midi = (octave + 1) * 12 + semitone;
return 440 * Math.pow(2, (midi - 69) / 12);
```

The note A4 is 440 Hz. Going up one octave (12 semitones) doubles the frequency. That formula is all of Western tuning in two lines.

### 9.3 Percussion

`playNoise` plays random values through a filter. It's used for punches, drum ticks and the quill scratch.

### 9.4 Music ([`startTheme`, line 249](../js/audio.js#L249))

A tune is a list of notes, where `"-"` means rest:

```js
const lead = [
  "E5", "E5", "E5", "-", "E5", "E5", "E5", "-",
  // ...
];
this.musicTimer = setInterval(() => { /* play the next note */ }, 155);
```

`setInterval` runs the function every 155 milliseconds. A smaller number means a faster tune.

**Why does sound only start after you click?** Browsers block audio until the user interacts with the page. That's why `init()` is called from the Start button.

---

## 10. Recording the video

**Where:** the `toggleDirectRecord` function in the HTML shell.

```js
const canvasStream = canvas.captureStream(60);
// ...add the audio track...
mediaRecorder = new MediaRecorder(combined, mimeType ? { mimeType } : {});
mediaRecorder.start();
```

- `captureStream(60)` turns the canvas into a live 60 frames-per-second video feed.
- `MediaRecorder` saves that feed into a `.webm` file.

**Worth knowing:** it records the canvas and game audio only. The start menu, toolbar and CSS scanline effect are HTML layers on top, so they are **not** in the exported file. A screen recorder captures everything you see.

---

## 11. Build and test scripts

These run with **Node.js**, which runs JavaScript outside a browser.

### 11.1 Build ([build.js](../.agents/skills/build-standalone/scripts/build.js))

**What it does:** pastes the CSS and four JavaScript files into the HTML, producing one file.

```js
html = html.replace(linkRe, () => `<style>\n${css}\n  </style>`);
```

`linkRe` is a **regular expression**: a pattern that finds the `<link>` tag so it can be swapped for the real styles.

**Why:** one file is easy to share and open, while four separate source files are easy to edit. It also refuses to overwrite an earlier numbered version, so you can always roll back.

### 11.2 Test ([simulate.js](../.agents/skills/verify-playback/scripts/simulate.js))

**What it does:** plays both game modes from start to finish with no browser, in a few seconds, and checks the results.

The trick is **mocks**: stand-ins that look like browser objects but only record what happened.

```js
fillText: (str) => { drawnTexts.add(String(str)); },
```

Instead of painting text, the fake canvas writes it down. Later the test checks that the old spelling "Jelf" was never drawn. It also checks that reading times are long enough.

```bash
node .agents/skills/verify-playback/scripts/simulate.js
```

**Why:** watching the whole show after every small change is slow, and it's easy to miss things.

---

## 12. Exercises

Do these in your **practice copy**. Save, then refresh `index_v3-101226.html`.

| # | Level | Try this | What you learn |
|---|---|---|---|
| 1 | Easy | In `config.js`, change `barfText` for Scope Creep. | Editing data. |
| 2 | Easy | In `drawJelf`, find the line containing `-1 + ox, -10 + oy` and change its colour `#ffd166` to `#4cc9f0`. | Hex colours and sprite parts. |
| 3 | Easy | In `renderOutro`, edit the `lamboColors` list. | Arrays. |
| 4 | Medium | Add a second enemy to `streetEnemies`: copy the first, and give it a new `name` and `x: 1100`. | The game handles any list length. |
| 5 | Medium | In `renderOutro`, replace the text `"HERE'S TO A GREAT 2027 — DoR INCLUDED*"` with `cfg.outroSubtitle`. | Connecting config to code. |
| 6 | Medium | Add your own chat line to `dialogue`. Run the test script and see whether the reading time passes. | Data plus testing. |
| 7 | Harder | Write a `playHoHo()` sound in `audio.js` using two low `playTone` calls, and call it when Santa laughs. | Writing a method and calling it. |
| 8 | Harder | Add a jump key to the street scene using `jelf.jumpOffset`. | Input, state and drawing together. |

**Debugging tip:** add `console.log(this.chatPhase);` at the top of `updateWorkshop`, watch the console, then remove it.

To package your practice version:

```bash
node .agents/skills/build-standalone/scripts/build.js --out practice.html --no-sync
```

---

## 13. What could be better

No codebase is perfect, and spotting weak points is part of learning. None of these stop the game working.

| Issue | Why it matters | Possible fix |
|---|---|---|
| `title`, `subtitle` and `outroSubtitle` in `config.js` are never used. | Editing them does nothing, which is confusing. The on-screen titles are typed directly into the HTML and `game.js`. | Use them, or delete them. |
| `game.js` is about 1,500 lines. | Harder to find things. | Split into street, chat and drawing files. |
| Many bare numbers, such as `338`, `1385` and `2.4`. | Their meaning isn't obvious. | Give them names: `const WORKSHOP_DOOR_X = 1385;` |
| Santa's Nice List always has 4 rows. | With more than 4 achievements the ticks start again from the top. | Draw rows to match the list length. |
| Some comments still say "Jelf". | Comments drift out of date. | Tidy them. |
| The test script names the current version file. | It must be edited for every new version. | Find the newest file automatically. |

---

## 14. Glossary

| Term | Meaning |
|---|---|
| **API** | A set of functions the browser or a library gives you. |
| **Bundle** | Several source files packaged into one. |
| **Callback** | A function you hand over to be called later. |
| **Canvas** | An HTML element you draw on with code. |
| **DOM** | The browser's live model of the page's elements. |
| **Event listener** | Code that waits for something, such as a key press. |
| **Frame** | One redraw of the screen. |
| **Method** | A function that belongs to an object or class. |
| **Mock** | A fake stand-in used for testing. |
| **State machine** | A design where the program is in one named state at a time, with rules for moving between them. |

---

## Suggested learning path

1. Sections 1, 2 and 5, then exercises 1 to 3.
2. Section 6, then exercises 4 to 6.
3. Sections 7.2, 7.3 and 7.6. These are the core ideas.
4. Sections 8 and 9, then exercises 7 and 8.

For deeper reading, [MDN Web Docs](https://developer.mozilla.org/) is the standard reference for HTML, CSS, JavaScript, Canvas and Web Audio.
