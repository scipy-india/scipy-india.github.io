// Switches the pretalx schedule on the programme page between its list and
// grid layouts. Every visit starts with the list.
(() => {
  const widget = document.querySelector("pretalx-schedule");
  const wrapper = document.querySelector(".sci-schedule");
  const buttons = document.querySelectorAll(".sci-schedule-view button");
  if (!widget || !wrapper || !buttons.length) return;

  // The widget looks for a scrolling ancestor once, when it starts, and a
  // sideways-scrolling panel found then would stop its day tabs from working.
  // So the panel only becomes scrollable after the widget is up.
  const whenWidgetIsUp = (run) => {
    customElements.whenDefined("pretalx-schedule").then(() => {
      const check = () => {
        if (widget.shadowRoot?.querySelector(".pretalx-schedule")) run();
        else setTimeout(check, 100);
      };
      setTimeout(check, 100);
    });
  };

  // A grid on a narrow screen relies on the resize listener set up next to the
  // widget in programme.md. All that is needed here is to fire a resize event
  // when the grid is asked for.
  const wantsWideBody = () =>
    widget.getAttribute("format") === "grid" && window.innerWidth <= 710;

  const widenForGrid = () => {
    if (!wantsWideBody()) return;
    window.dispatchEvent(new Event("resize"));
  };

  // The widget also reads the width once more when its data arrives, with no
  // event to hook into. If that drops it back to the list, ask again.
  whenWidgetIsUp(() => {
    const root = widget.shadowRoot.querySelector(".pretalx-schedule");
    new MutationObserver(() => {
      if (root.classList.contains("list-schedule")) widenForGrid();
    }).observe(root, { attributes: true, attributeFilter: ["class"] });
  });

  const apply = (format) => {
    widget.setAttribute("format", format);
    whenWidgetIsUp(() => {
      const current = widget.getAttribute("format");
      wrapper.classList.toggle("sci-schedule--grid", current === "grid");
      widenForGrid();
    });
    buttons.forEach((button) => {
      button.setAttribute(
        "aria-pressed",
        String(button.dataset.format === format),
      );
    });
  };

  buttons.forEach((button) => {
    button.addEventListener("click", () => apply(button.dataset.format));
  });
})();
