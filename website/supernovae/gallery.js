(() => {
  const stages = {
    oct: {
      date: "October 3 and 7, 2026.",
      detail: "The white marks bracket each supernova’s position. The October images show how much light was already there before the two sources brightened.",
      alt: ["October reference above a bright elongated galaxy.", "October reference with a faint galaxy near the center."]
    },
    nov: {
      date: "November 6, 2026.",
      detail: "Both positions brightened. Relative to October, IlliniSky measured 26.03 AB mag for SN 2026anng and 25.22 AB mag for SN 2026anne. A smaller magnitude means a brighter source.",
      alt: ["A new bump on the north edge of the galaxy.", "New light just northwest of the galaxy center."]
    },
    dec: {
      date: "December 1, 2026.",
      detail: document.getElementById("detail").textContent,
      alt: ["A bright point above the nearby galaxy.", "A bright point close to the center of the fainter galaxy."]
    },
    diff: {
      date: "December 1 minus October.",
      detail: "Subtracting October’s light leaves a bright point between each pair of marks. Small patches around the galaxies can be artifacts of the subtraction.",
      alt: ["A compact positive residual with a smaller patch to the south.", "A compact positive residual at the reported position."]
    },
    prism: {
      date: "December 6, 2026.",
      detail: "The dips near 968 and 915 nm are signatures of singly ionized silicon. R. Tata and Ayan Mitra used the spectra to classify these two supernovae as Type Ia.",
      alt: ["R. Tata’s spectrum shows the silicon absorption near 968 nm.", "Ayan Mitra’s spectrum shows the silicon absorption near 915 nm."]
    }
  };
  const viewer = document.querySelector(".viewer");
  const frames = [...viewer.querySelectorAll(".frame")];
  const steps = [...viewer.querySelectorAll("[data-frame]")];
  const play = document.getElementById("play");
  const key = document.getElementById("key");
  const scale = key.textContent;
  const duration = 5500;
  let current = steps.findIndex(button => button.getAttribute("aria-pressed") === "true");
  let timer;
  let resume = false;

  function url(frame, id) {
    return frame.dataset.name + "-" + id + (id === "prism" ? ".svg" : ".png");
  }

  function show(index) {
    current = (index + steps.length) % steps.length;
    const id = steps[current].dataset.frame;
    const stage = stages[id];
    viewer.classList.toggle("spectra", id === "prism");
    steps.forEach((button, i) => button.setAttribute("aria-pressed", String(i === current)));
    frames.forEach((frame, i) => {
      const img = frame.querySelector("img");
      frame.href = img.src = url(frame, id);
      img.alt = "SN " + frame.dataset.name + ". " + stage.alt[i];
    });
    document.getElementById("epoch").textContent = stage.date;
    document.getElementById("detail").textContent = stage.detail;
    key.textContent = id === "prism" ? "Flux in 10⁻¹⁸ erg s⁻¹ cm⁻² Å⁻¹ · Shading ±1σ" : scale;
  }

  function pause(canResume = false) {
    resume = canResume;
    clearTimeout(timer);
    timer = undefined;
    play.querySelector("span").textContent = resume ? "Resume" : "Play sequence";
    play.querySelector("path").setAttribute("d", "M6 4v16l13-8z");
  }

  function advance() {
    if (current + 1 === steps.length) return pause();
    show(current + 1);
    timer = setTimeout(advance, duration);
  }

  function choose(index) {
    pause();
    show(index);
  }

  play.addEventListener("click", () => {
    if (timer) return pause(true);
    if (!resume) show(0);
    play.querySelector("span").textContent = "Pause";
    play.querySelector("path").setAttribute("d", "M5 4h4v16H5zM15 4h4v16h-4z");
    timer = setTimeout(advance, duration);
  });
  steps.forEach((button, i) => button.addEventListener("click", () => choose(i)));
  document.getElementById("prev").addEventListener("click", () => choose(current - 1));
  document.getElementById("next").addEventListener("click", () => choose(current + 1));
  viewer.addEventListener("keydown", event => {
    if (event.key === "ArrowLeft") choose(current - 1);
    if (event.key === "ArrowRight") choose(current + 1);
  });
  document.addEventListener("visibilitychange", () => {
    if (document.hidden && timer) pause(true);
  });
  viewer.querySelectorAll("[hidden]").forEach(el => { el.hidden = false; });
  Object.keys(stages).forEach(id => frames.forEach(frame => { new Image().src = url(frame, id); }));
  show(current);
})();
