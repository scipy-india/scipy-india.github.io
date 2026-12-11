---
myst:
  html_meta:
    "description": "Programme for the SciPy India 2026 Conference"
---

# Programme

This is the schedule for both days of the conference. All times are in Indian Standard Time (IST). Select a session to read its abstract and see who is presenting it. Small changes are still possible, so please check back closer to the day.

If the schedule does not load below, you can [open it on pretalx](https://cfp.scipy.in/scipy-india-2026/schedule/).

```{raw} html
<div class="sci-schedule-view" role="group" aria-label="Schedule layout">
  <button type="button" data-format="list" aria-pressed="true">List</button>
  <button type="button" data-format="grid" aria-pressed="false">Grid</button>
</div>
<div class="sci-schedule">
  <pretalx-schedule
    event-url="https://cfp.scipy.in/scipy-india-2026/"
    locale="en"
    format="list"
    style="--pretalx-clr-primary: #2b56a3"
  ></pretalx-schedule>
  <noscript>
    <div class="pretalx-widget">
      <div class="pretalx-widget-info-message">
        JavaScript is disabled in your browser. To see the schedule without JavaScript, please
        <a target="_blank" rel="noopener" href="https://cfp.scipy.in/scipy-india-2026/schedule/">open it on pretalx</a>.
      </div>
    </div>
  </noscript>
</div>
<script>
  (() => {
    const widget = document.querySelector("pretalx-schedule");
    // On a narrow screen the schedule only draws a list. It decides that from the
    // body's width on every resize event, and a phone fires those whenever its
    // address bar hides or shows. For a grid on a phone, the body is made wide
    // while such an event is handled and put back before the next paint. This
    // listener has to be the first one on the page, hence its place here.
    let restore = null;
    window.addEventListener("resize", () => {
      if (restore !== null || widget.getAttribute("format") !== "grid" || window.innerWidth > 710) return;
      const before = document.body.style.minWidth;
      document.body.style.minWidth = "1024px";
      restore = requestAnimationFrame(() => {
        document.body.style.minWidth = before;
        restore = null;
      });
    });
  })();
</script>
<script type="text/javascript" src="https://cfp.scipy.in/scipy-india-2026/widgets/schedule.js" async></script>
<script src="_static/schedule-view.js" defer></script>
```
