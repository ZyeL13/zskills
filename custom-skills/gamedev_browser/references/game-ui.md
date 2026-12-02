# Game UI

Adapted from skills/disciplines/game-ui-ux and its references/layout-and-flow.md in the source repo recorded in SOURCES.md. The source patterns were engine-neutral with Godot and Unity widget APIs. This module translates them to the browser, where game UI is a DOM overlay above the WebGL canvas, styled with CSS and driven by JavaScript events.

## Lay out with anchors and flexible containers

- Anchor elements to edges, corners, or center and let flexible containers flow children, and never position UI with absolute pixels, because absolute positions break at the first new resolution.

```css
/* HUD anchored to the viewport corners, flowing with flexbox. */
#hud {
  position: fixed;
  inset: 0;
  pointer-events: none;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
}
#hud-top-left { align-self: flex-start; }
#hud-bottom-center { align-self: center; display: flex; gap: 8px; }
```

- Use CSS flexbox and grid for rows, columns, and grids of children, so hearts, ammo pips, and inventory slots space themselves instead of needing hand-placed coordinates.

- Design against a reference resolution such as 1920 by 1080, scale text and spacing with relative units or a root font size tied to viewport size, and decide an aspect policy for extra width or height, either expanding the layout or letterboxing it.

- Re-apply layout on resize and orientation change, not once at startup, because the viewport can change at any time in a browser window.

## Respect the safe area

- Inset critical UI from screen edges with the CSS safe-area environment variables, so notches, rounded corners, and overscan never clip health, ammo, or prompts.

```css
#hud-safe {
  padding-top: env(safe-area-inset-top, 0px);
  padding-right: env(safe-area-inset-right, 0px);
  padding-bottom: env(safe-area-inset-bottom, 0px);
  padding-left: env(safe-area-inset-left, 0px);
}
```

- Keep critical elements inside the safe inset and let decorative elements bleed to the edge, and verify on a narrow phone aspect and an ultrawide aspect, not only on a desktop monitor.

## Make every screen navigable

- Focus one control whenever a screen opens, define a focus order that a keyboard or gamepad can walk, and show a clear focus highlight, because a menu with nothing selected strands controller players.

- Use native focusable elements such as buttons with visible focus styles, keep tab order matching visual order, and trap focus inside modal screens so navigation cannot escape to the game behind the overlay.

```js
function showScreen(screen) {
  screen.hidden = false;
  const first = screen.querySelector('[data-autofocus]') || screen.querySelector('button');
  if (first) first.focus();
}
```

- Support mouse and focus navigation together, so switching input device never strands the player, and swap prompts to match the last-used device, showing gamepad glyphs to a gamepad player and key names to a keyboard player.

- Scale text with the UI and offer a text size option, because tiny fixed font sizes turn unreadable on a television at distance or a small phone.

## Model screens as a stack

- Push screens onto a stack and pop them to return, handing input and visibility to the top screen, because boolean flags for pause, settings, and inventory become unmanageable.

```js
class ScreenStack {
  constructor() { this.stack = []; }
  push(screen) {
    const current = this.top();
    if (current) current.element.hidden = true;
    this.stack.push(screen);
    showScreen(screen.element);
    screen.onShow?.();
  }
  pop() {
    const screen = this.stack.pop();
    if (screen) {
      screen.element.hidden = true;
      screen.onHide?.();
    }
    const current = this.top();
    if (current) showScreen(current.element);
  }
  top() { return this.stack[this.stack.length - 1]; }
}
```

- Pause the game under a pause overlay and keep the overlay itself responsive, and make the back action simply pop the stack so overlays and return paths stay trivial.

## Drive the HUD from events

- Subscribe the HUD to game events and update only when they fire, because per-frame polling couples UI to gameplay internals and runs work even when nothing changed.

```js
// Gameplay emits events. The HUD listens and updates only on change.
const bus = new EventTarget();

function emitHealth(current, max) {
  bus.dispatchEvent(new CustomEvent('health-changed', { detail: { current, max } }));
}

bus.addEventListener('health-changed', (event) => {
  const { current, max } = event.detail;
  document.querySelector('#health-bar').style.width = `${(current / max) * 100}%`;
});
```

- Keep strings externalized from layout and let containers size to content, because translations overflow buttons sized for one language.

- Distinguish diegetic UI that lives inside the world, such as a health readout on a character suit, from non-diegetic overlays, and pick deliberately per element, because mixing them without intent confuses readability.

## Verify across screens

- Resize the window through several aspect ratios, navigate every screen with keyboard only, and confirm focus, scaling, and safe-area insets at each size.

- Report what you observed at which resolutions, including any element that clipped, overlapped, or lost focus, rather than claiming the UI works in general.
