# Interactive program template

Start with the fold/cusp explorer in
[`_includes/singularity-normal-app.html`](../_includes/singularity-normal-app.html).
`_includes/head.html` loads [the shared stylesheet](../public/css/interactive-program.css).
Use `interactive-program` to adopt common controls on a legacy figure without
rearranging it. Add `interactive-program--full` for the standard complete panel.

```html
<section class="interactive-program interactive-program--full" aria-labelledby="example-title">
  <header class="ip-header">
    <p class="ip-kicker">Computed model</p>
    <h3 class="ip-title" id="example-title">What changes when the input doubles?</h3>
    <p class="ip-intro">Move the slider. The dot shows the square of the input.</p>
  </header>
  <div class="ip-controls">
    <div class="ip-formula">
      <math><mi>y</mi><mo>=</mo><msup><mi>x</mi><mn>2</mn></msup></math>
      <span>The output is the input multiplied by itself.</span>
    </div>
    <!-- Add the labeled control and its current value. -->
  </div>
  <div class="ip-readout" role="status"><!-- State the result in words. --></div>
  <div class="ip-plots">
    <div class="ip-panel"><h3>A · Input and output</h3><!-- Labeled plot. --></div>
  </div>
  <div class="ip-key"><!-- Explain colors and marks. --></div>
  <p class="ip-note"><!-- Give units, model limits and/or source. --></p>
</section>
```

- **Explain what the reader can learn.** State the question, what the control
  changes, and what the plot does and does not establish. Define each symbol
  and technical term on first use. Label presets by the result or event.
- **Math.** Use native MathML in controls and for numbers that update after a
  page loads. Use the blog’s KaTeX for longer article equations. Keep formula,
  input and plot notation identical. Use `ip-number` for changing tabular
  values. A long equation should scroll inside its own line, never widen the page.
- **Colors.** Use tokens for text, surface and borders. `--ip-curve`,
  `--ip-target`, `--ip-answer` and `--ip-rival` give blue, rust, teal and violet
  in both themes. Keep the meaning of each color stable inside a figure and use
  line/marker shapes and text as well as color. Preserve domain-specific plot
  palettes where colors already encode scientific meaning.
- **Interaction.** Keep state when changing the display (theme, overlays or
  geometry). Use real labeled inputs, buttons and an explicit selected state.
  Avoid fixed-width plots or scroll-trapping frames. Test 320px and 400px,
  laptop and desktop, both themes, keyboard and touch, and verify any named
  presets and displayed values against the model.
- **Standalone HTML.** Load `interactive-standalone.css`,
  `interactive-program.css` and `interactive-standalone.js` when you do not
  have the Jekyll header. The last asset follows the parent page’s theme for
  same-origin iframes without resetting their state.

Keep Proof Atlas on its dedicated theme. Its graph cards and evidence controls have independently tested contrast and tap-target sizes, so do not wrap that workspace in the generic control scope.
