// Progressive enhancement: retain the exact supplier image URL.
// Only near-viewport images get an eager request and a single bounded retry.
(() => {
  const MIN_WIDTH = 360;
  const MIN_HEIGHT = 270;
  const INITIAL_TIMEOUT_MS = 8000;
  const RETRY_TIMEOUT_MS = 12000;

  for (const image of document.querySelectorAll("img[data-product-image]")) {
    const container = image.parentElement;
    const fallback = container.querySelector("[data-image-fallback]");
    const qualityNote = container.querySelector("[data-image-quality]");
    const originalSource = image.src;
    const placeholderClass = container.classList.contains("offer-card__media")
      ? "offer-card__media--placeholder"
      : "product-card__media--placeholder";
    // Category-cover images are eager; start their watchdog without waiting for scrolling.
    let activated = image.loading === "eager";
    let retried = false;
    let timer = null;

    // naturalWidth can be available from headers while bytes are still arriving.
    const isLoaded = () => image.complete && image.naturalWidth > 0 && image.naturalHeight > 0;

    const clearWatch = () => {
      if (timer !== null) {
        clearTimeout(timer);
        timer = null;
      }
    };
    const showFallback = () => {
      clearWatch();
      image.hidden = true;
      if (qualityNote) qualityNote.hidden = true;
      container.classList.add(placeholderClass);
      if (fallback) fallback.hidden = false;
    };
    const assessResolution = () => {
      if (!isLoaded()) {
        showFallback();
        return;
      }
      clearWatch();
      // A late successful response can recover from a temporary fallback.
      image.hidden = false;
      container.classList.remove(placeholderClass);
      if (fallback) fallback.hidden = true;
      if (qualityNote) qualityNote.hidden = true;
      if (image.naturalWidth < MIN_WIDTH || image.naturalHeight < MIN_HEIGHT) {
        image.style.maxWidth = image.naturalWidth + "px";
        image.style.maxHeight = image.naturalHeight + "px";
        if (qualityNote) qualityNote.hidden = false;
      } else {
        if (image.style.maxWidth) image.style.maxWidth = "";
        if (image.style.maxHeight) image.style.maxHeight = "";
      }
    };
    const armWatch = () => {
      clearWatch();
      if (!activated || isLoaded()) return;
      timer = setTimeout(
        retryOrFallback, retried ? RETRY_TIMEOUT_MS : INITIAL_TIMEOUT_MS
      );
    };
    const retryOrFallback = () => {
      clearWatch();
      if (isLoaded()) {
        assessResolution();
        return;
      }
      if (!activated || retried || !originalSource) {
        showFallback();
        return;
      }
      retried = true;
      // Preserve source identity, signatures and product association. No
      // cache-busting URLs, proxy, third-party scripts or whole-page prefetch.
      image.loading = "eager";
      image.src = originalSource;
      armWatch();
    };

    image.addEventListener("error", retryOrFallback);
    image.addEventListener("load", assessResolution);
    if (isLoaded()) {
      assessResolution();
    } else if (image.complete && image.loading !== "lazy") {
      retryOrFallback();
    } else if (activated) {
      armWatch();
    }

    // Some mobile browser/CDN combinations do not immediately start native
    // lazy requests after scrolling. Activate only when the card approaches
    // the viewport. Observe the container so a fallback can still recover.
    if (typeof IntersectionObserver === "function" && !activated && !isLoaded()) {
      const observer = new IntersectionObserver((entries) => {
        if (!entries.some(entry => entry.isIntersecting)) return;
        observer.unobserve(container);
        activated = true;
        if (isLoaded()) {
          assessResolution();
        } else if (image.hidden) {
          retryOrFallback();
        } else {
          image.loading = "eager";
          armWatch();
        }
      }, { rootMargin: "200px 0px" });
      observer.observe(container);
    }
  }
})();
