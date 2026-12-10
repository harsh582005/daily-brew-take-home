const products = ["classic", "hazelnut"];
const currency = new Intl.NumberFormat("en-IN", { style: "currency", currency: "INR", maximumFractionDigits: 0 });

async function readJson(path) {
  const response = await fetch(path);
  if (!response.ok) throw new Error(`Could not load ${path} (${response.status})`);
  return response.json();
}

function fillProduct(product) {
  document.title = `${product.shortName} | Daily Brew`;
  document.getElementById("crumb-name").textContent = product.shortName;
  document.getElementById("product-eyebrow").textContent = product.eyebrow;
  document.getElementById("product-title").textContent = product.name;
  document.getElementById("product-description").textContent = product.description;
  document.getElementById("rating-text").textContent = `${product.rating} · ${product.reviewCount} reviews`;
  document.getElementById("price").textContent = currency.format(product.priceInr);
  document.getElementById("mrp").textContent = currency.format(product.mrpInr);
  document.getElementById("saving").textContent = `Save ${Math.round((1 - product.priceInr / product.mrpInr) * 100)}%`;
  document.getElementById("button-price").textContent = currency.format(product.priceInr);
  document.getElementById("pack-size").textContent = product.packSize;
  document.getElementById("visual-flavour").textContent = product.shortName.toUpperCase();
  document.getElementById("visual-pack").textContent = product.packSize;
  document.getElementById("benefits").replaceChildren(...product.benefits.map((benefit) => {
    const item = document.createElement("div"); item.className = "benefit"; item.textContent = benefit; return item;
  }));
  document.getElementById("ingredients").textContent = product.ingredients;
  document.getElementById("serving").textContent = product.serving;
  document.getElementById("faqs").replaceChildren(...product.faqs.map(({ q, a }) => {
    const details = document.createElement("details");
    const summary = document.createElement("summary"); summary.textContent = q;
    const answer = document.createElement("p"); answer.textContent = a;
    details.append(summary, answer); return details;
  }));
  document.getElementById("review-score").textContent = `${product.rating} / 5`;
  document.getElementById("review-count").textContent = `Based on ${product.reviewCount} verified reviews`;
  document.getElementById("reviews").replaceChildren(...product.reviews.map((review) => {
    const article = document.createElement("article"); article.className = "review-card";
    const stars = document.createElement("span"); stars.className = "stars"; stars.textContent = "★★★★★";
    const quote = document.createElement("p"); quote.textContent = `“${review.text}”`;
    const byline = document.createElement("strong"); byline.textContent = `${review.name} · ${review.location}`;
    article.append(stars, quote, byline); return article;
  }));
}

function offerIsActive(offer, now = new Date()) {
  if (!offer.enabled) return false;
  const today = new Date(Date.UTC(now.getFullYear(), now.getMonth(), now.getDate()));
  const start = new Date(`${offer.startDate}T00:00:00.000Z`);
  const endExclusive = new Date(`${offer.endDate}T00:00:00.000Z`);
  endExclusive.setUTCDate(endExclusive.getUTCDate() + 1);
  return today >= start && today < endExclusive;
}

async function init() {
  try {
    const params = new URLSearchParams(location.search);
    const initialId = products.includes(params.get("product")) ? params.get("product") : "classic";
    const selector = document.getElementById("product-select");
    const productData = await Promise.all(products.map(async (id) => [id, await readJson(`products/${id}.json`)]));
    const byId = Object.fromEntries(productData);
    selector.replaceChildren(...productData.map(([id, product]) => { const option = document.createElement("option"); option.value = id; option.textContent = product.shortName; return option; }));
    selector.value = initialId;
    fillProduct(byId[initialId]);
    selector.addEventListener("change", () => {
      fillProduct(byId[selector.value]);
      history.replaceState(null, "", `?product=${encodeURIComponent(selector.value)}`);
    });
    const offer = await readJson("config/offer.json");
    if (offerIsActive(offer)) {
      const banner = document.getElementById("offer");
      const title = document.createElement("strong"); title.textContent = offer.title;
      const message = document.createElement("span"); message.textContent = offer.message;
      banner.replaceChildren(title, message); banner.hidden = false;
    }
    document.querySelector(".add-button").addEventListener("click", () => {
      const toast = document.getElementById("toast"); toast.textContent = "Added to your bag (demo)"; toast.classList.add("show");
      setTimeout(() => toast.classList.remove("show"), 2200);
    });
  } catch (error) {
    document.getElementById("product-title").textContent = "We couldn't load this product.";
    console.error(error);
  }
}

init();
