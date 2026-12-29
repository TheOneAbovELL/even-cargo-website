const menu = document.querySelector(".menu");
const nav = document.getElementById("nav");

function setMenu(open) {
  nav.classList.toggle("open", open);
  menu.setAttribute("aria-expanded", String(open));
}

menu.addEventListener("click", () => setMenu(!nav.classList.contains("open")));
nav.addEventListener("click", (e) => { if (e.target.closest("a")) setMenu(false); });
document.addEventListener("keydown", (e) => { if (e.key === "Escape") setMenu(false); });

// Count the headline numbers up once, when they first come into view.
if (!matchMedia("(prefers-reduced-motion: reduce)").matches && "IntersectionObserver" in window) {
  const observer = new IntersectionObserver((entries) => {
    for (const { target, isIntersecting } of entries) {
      if (!isIntersecting) continue;
      observer.unobserve(target);
      const final = target.textContent;
      const end = Number(target.dataset.count);
      const suffix = target.dataset.suffix || "";
      let start;
      const tick = (time) => {
        start ??= time;
        const t = Math.min((time - start) / 1100, 1);
        target.textContent = t < 1
          ? Math.round(end * (1 - (1 - t) ** 3)).toLocaleString("en-US") + suffix
          : final;
        if (t < 1) requestAnimationFrame(tick);
      };
      requestAnimationFrame(tick);
    }
  }, { threshold: 0.6 });
  document.querySelectorAll("[data-count]").forEach((el) => observer.observe(el));
}

// Six-step model: pick a stop, or ride to the next one, and the scooter moves there.
const model = document.querySelector(".model");
if (model) {
  const stops = [...model.children];
  const ride = document.querySelector(".ride");
  const next = ride.querySelector("button");
  const status = ride.querySelector("p");
  let current = 0;

  const rider = document.createElement("li");
  rider.className = "rider";
  rider.setAttribute("aria-hidden", "true");
  rider.innerHTML = '<svg viewBox="0 0 64 48"><circle cx="13" cy="39" r="7" fill="#132a4a"/><circle cx="51" cy="39" r="7" fill="#132a4a"/><path d="M6 34q2-12 16-10l6 9h12l6-17h7l-5 19q-2 4-8 4H24q-3-8-11-6z" fill="#3f6fad"/><path d="M22 24l5-13q7-3 10 3l8 6-3 4-9-5-3 9 9 3-2 8-5-1 1-4-12-4z" fill="#132a4a"/><circle cx="33" cy="7" r="6.5" fill="#f2943b"/><rect x="5" y="15" width="14" height="11" rx="2" fill="#f2943b"/></svg>';

  function place() {
    const stop = stops[current].querySelector(".stop");
    const x = Math.max(0, stops[current].offsetLeft + stop.offsetLeft - 4);
    const y = stops[current].offsetTop + stop.offsetTop - rider.offsetHeight + 2;
    rider.style.transform = `translate(${x}px, ${y}px)`;
  }

  function go(index) {
    current = index;
    stops.forEach((li, i) => {
      li.classList.toggle("done", i <= index);
      if (i === index) li.setAttribute("aria-current", "step");
      else li.removeAttribute("aria-current");
    });
    const title = stops[index].querySelector("h3").textContent;
    status.textContent = `Step ${index + 1} of ${stops.length}: ${title}`;
    next.textContent = index === stops.length - 1 ? "Start again" : "Ride to the next stop";
    place();
  }

  stops.forEach((li, i) => {
    const old = li.querySelector(".stop");
    const button = document.createElement("button");
    button.type = "button";
    button.className = "stop";
    button.textContent = i + 1;
    button.setAttribute("aria-label", `Go to step ${i + 1}: ${li.querySelector("h3").textContent}`);
    button.addEventListener("click", () => go(i));
    old.replaceWith(button);
  });

  model.append(rider);
  ride.hidden = false;
  next.addEventListener("click", () => go((current + 1) % stops.length));
  new ResizeObserver(place).observe(model);
  go(0);
}

// Copy the email address, for visitors without an email app set up.
const copy = document.querySelector(".copy");
if (copy && navigator.clipboard) {
  const said = document.querySelector(".copied");
  copy.hidden = false;
  copy.addEventListener("click", async () => {
    let done = true;
    try {
      await navigator.clipboard.writeText(copy.dataset.copy);
    } catch {
      // Some browsers block the clipboard API, so copy from a temporary field.
      const field = document.createElement("textarea");
      field.value = copy.dataset.copy;
      document.body.append(field);
      field.select();
      done = document.execCommand("copy");
      field.remove();
    }
    said.textContent = done ? "Email address copied." : "Could not copy. Select the address above instead.";
  });
}
