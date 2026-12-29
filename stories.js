// Women's stories. Fill photo, quote and story from the coffee-table book,
// in each woman's own words. Empty fields show as "to be added".
const stories = [
  { name: "Sarita", city: "Nagpur", photo: "", quote: "", story: "" },
  { name: "Alina", city: "Nagpur", photo: "", quote: "", story: "" },
  { name: "Manpreet Kaur", city: "Ludhiana", photo: "", quote: "", story: "" },
  { name: "Sita", city: "Delhi", photo: "", quote: "", story: "" },
  { name: "Hemlata", city: "Udaipur", photo: "", quote: "", story: "" },
  { name: "Shakuntala", city: "Delhi", photo: "", quote: "", story: "" },
  { name: "Maya", city: "Delhi", photo: "", quote: "", story: "" },
  { name: "Sweety", city: "Beed", photo: "", quote: "", story: "" },
  { name: "Samreen", city: "Cuttack", photo: "", quote: "", story: "" },
  { name: "Kiran", city: "Indore", photo: "", quote: "", story: "" },
  { name: "Sunita", city: "Delhi", photo: "", quote: "", story: "" },
];

const list = document.getElementById("story-list");

function add(parent, tag, text, className) {
  const el = document.createElement(tag);
  if (text) el.textContent = text;
  if (className) el.className = className;
  parent.append(el);
  return el;
}

for (const woman of stories) {
  const full = woman.photo || woman.quote || woman.story;
  const card = add(list, "li", "", full ? "story" : "story brief");
  const portrait = add(card, "div", "", "portrait");
  if (woman.photo) {
    const photo = add(portrait, "img");
    photo.src = woman.photo;
    photo.alt = `${woman.name}, ${woman.city}`;
    photo.loading = "lazy";
  } else {
    add(portrait, "b", woman.name[0]).setAttribute("aria-hidden", "true");
  }
  const body = add(card, "div");
  add(body, "h3", woman.name);
  add(body, "p", woman.city);
  if (woman.quote) add(body, "blockquote", `“${woman.quote}”`);
  if (woman.story) add(body, "p", woman.story);
}

document.getElementById("story-note").hidden = stories.every((w) => w.photo && w.quote && w.story);
