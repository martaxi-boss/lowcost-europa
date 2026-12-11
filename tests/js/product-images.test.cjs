// Run with: node --test tests/js/product-images.test.cjs
// Pure built-in Node test runner: no browser, remote images or npm dependencies.
const assert = require("node:assert/strict");
const { readFileSync } = require("node:fs");
const path = require("node:path");
const test = require("node:test");
const vm = require("node:vm");

const code = readFileSync(
  path.resolve(__dirname, "../../apps/storefront/static/storefront/product-images.js"),
  "utf8"
);

function makeImage({
  width = 0, height = 0, complete = false, loading = "lazy", offer = true,
  observe = false,
} = {}) {
  const listeners = {};
  const timers = new Map();
  let nextTimer = 0;
  let intersect;
  let assignments = 0;
  let source = 'https://ae-pic-a1.aliexpress-media.com/kf/test-product.jpg';
  const fallback = { hidden: true };
  const quality = { hidden: true };
  const classes = new Set([offer ? "offer-card__media" : "product-card__media"]);
  const container = {
    classList: {
      contains(name) { return classes.has(name); },
      add(name) { classes.add(name); },
      remove(name) { classes.delete(name); },
    },
    querySelector(selector) {
      if (selector === "[data-image-fallback]") return fallback;
      if (selector === "[data-image-quality]") return quality;
      return null;
    },
  };
  const image = {
    naturalWidth: width,
    naturalHeight: height,
    complete,
    loading,
    get src() { return source; },
    set src(value) { source = value; assignments++; },
    hidden: false,
    style: {},
    parentElement: container,
    addEventListener(name, callback) { listeners[name] = callback; },
  };
  const env = {
    setTimeout(callback, ms) {
      const id = ++nextTimer;
      timers.set(id, { callback, ms });
      return id;
    },
    clearTimeout(id) { timers.delete(id); },
    document: { querySelectorAll(selector) {
      assert.equal(selector, "img[data-product-image]");
      return [image];
    } },
  };
  if (observe) env.IntersectionObserver = class {
    constructor(callback, options) {
      assert.equal(options.rootMargin, "200px 0px");
      intersect = () => callback([{ isIntersecting: true }]);
    }
    observe(target) { assert.equal(target, container); }
    unobserve(target) { assert.equal(target, container); }
  };
  vm.runInNewContext(code, env);
  return {
    image, fallback, quality, classes, timers,
    fire: (name) => listeners[name](),
    intersect: () => intersect(),
    assignments: () => assignments,
    expire: () => {
      const [id, entry] = timers.entries().next().value;
      timers.delete(id);
      entry.callback();
      return entry.ms;
    },
  };
}

test("a not-yet-requested lazy image is never prematurely replaced", () => {
  const state = makeImage({ complete: true, width: 0, height: 0, loading: "lazy" });
  assert.equal(state.image.hidden, false);
  assert.equal(state.fallback.hidden, true);
  state.image.naturalWidth = 1080;
  state.image.naturalHeight = 1080;
  state.image.complete = true;
  state.fire("load");
  assert.equal(state.image.hidden, false);
  assert.equal(state.quality.hidden, true);
});

test("a failed remote image is replaced by an honest placeholder", () => {
  const state = makeImage({ offer: false });
  state.fire("error");
  assert.equal(state.image.hidden, true);
  assert.equal(state.fallback.hidden, false);
  assert.equal(state.quality.hidden, true);
  assert.equal(state.classes.has("product-card__media--placeholder"), true);
});

test("small supplier images are labelled and not upscaled", () => {
  const state = makeImage({ width: 123, height: 123, complete: true });
  assert.equal(state.image.hidden, false);
  assert.equal(state.quality.hidden, false);
  assert.equal(state.image.style.maxWidth, "123px");
  assert.equal(state.image.style.maxHeight, "123px");
  assert.equal(state.fallback.hidden, true);
});

test("large images are shown without a warning", () => {
  const state = makeImage({ width: 1080, height: 1080, complete: true });
  assert.equal(state.image.hidden, false);
  assert.equal(state.quality.hidden, true);
  assert.equal(state.image.style.maxWidth, undefined);
});

test("already-failed eager images get one retry before a fallback", () => {
  const state = makeImage({ width: 0, height: 0, complete: true, loading: "eager" });
  assert.equal(state.assignments(), 1);
  assert.equal(state.image.hidden, false);
  assert.equal(state.expire(), 12000);
  assert.equal(state.image.hidden, true);
  assert.equal(state.fallback.hidden, false);
});

test("a lazy image that later fails gets a placeholder on error", () => {
  const state = makeImage({ width: 0, height: 0, complete: true, loading: "lazy" });
  state.fire("error");
  assert.equal(state.image.hidden, true);
  assert.equal(state.fallback.hidden, false);
});

test("offscreen images stay lazy; near-viewport image gets one bounded retry", () => {
  const state = makeImage({ observe: true });
  const original = state.image.src;
  assert.equal(state.image.loading, "lazy");
  assert.equal(state.timers.size, 0);
  state.intersect();
  assert.equal(state.image.loading, "eager");
  assert.equal(state.assignments(), 0);
  assert.equal(state.expire(), 8000);
  assert.equal(state.assignments(), 1);
  assert.equal(state.image.src, original);
  assert.equal(state.fallback.hidden, true);
  assert.equal(state.expire(), 12000);
  assert.equal(state.assignments(), 1);
  assert.equal(state.image.hidden, true);
  assert.equal(state.fallback.hidden, false);
  assert.equal(state.timers.size, 0);
});

test("a late original image recovers after a visible timeout", () => {
  const state = makeImage({ observe: true });
  state.intersect();
  state.expire();
  state.expire();
  assert.equal(state.fallback.hidden, false);
  state.image.naturalWidth = 1000;
  state.image.naturalHeight = 1000;
  state.image.complete = true;
  state.fire("load");
  assert.equal(state.image.hidden, false);
  assert.equal(state.fallback.hidden, true);
  assert.equal(state.classes.has("offer-card__media--placeholder"), false);
  assert.equal(state.timers.size, 0);
});

test("visible remote errors retry once, then show an honest fallback", () => {
  const state = makeImage({ observe: true });
  state.intersect();
  state.fire("error");
  assert.equal(state.assignments(), 1);
  assert.equal(state.fallback.hidden, true);
  state.fire("error");
  assert.equal(state.assignments(), 1);
  assert.equal(state.fallback.hidden, false);
  assert.equal(state.timers.size, 0);
});


test("headers with natural dimensions are not a completed image", () => {
  const state = makeImage({ observe: true });
  state.intersect();
  state.image.naturalWidth = 2000;
  state.image.naturalHeight = 2000;
  assert.equal(state.image.complete, false);
  assert.equal(state.expire(), 8000);
  assert.equal(state.assignments(), 1);
  assert.equal(state.timers.size, 1);
  state.image.complete = true;
  state.fire("load");
  assert.equal(state.timers.size, 0);
  assert.equal(state.fallback.hidden, true);
});

test("eager category covers start their bounded watchdog without intersection", () => {
  const state = makeImage({ loading: "eager", observe: false });
  assert.equal(state.timers.size, 1);
  assert.equal(state.expire(), 8000);
  assert.equal(state.assignments(), 1);
  assert.equal(state.expire(), 12000);
  assert.equal(state.image.hidden, true);
  assert.equal(state.fallback.hidden, false);
});

test("incomplete image with dimensions when initialized keeps its watchdog", () => {
  const state = makeImage({ width: 2000, height: 2000, loading: "eager", complete: false });
  assert.equal(state.timers.size, 1);
  assert.equal(state.image.hidden, false);
  state.image.complete = true;
  state.fire("load");
  assert.equal(state.timers.size, 0);
  assert.equal(state.fallback.hidden, true);
});
