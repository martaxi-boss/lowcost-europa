// Progressive enhancement: retain the exact supplier image URL.
// Only near-viewport images get an eager request and a single bounded retry.
(() => {
  const MIN_WIDTH = 360;
  const MIN_HEIGHT = 270;
  const INITIAL_TIMEOUT_MS = 6000;
  const RETRY_TIMEOUT_MS = 10000;

  for (const image of document.querySelectorAll("img[data-product-image]")) {
    const container = image.parentElement;
    const fallback = container.querySelector("[data-image-fallback]");
    const qualityNote = container.querySelector("[data-image-quality]");
    const originalSource = image.src;
    const placeholderClass = container.classList.contains("offer-card__media")
      ? "offer-card__media--placeholder"
      : "product-card__media--placeholder";
    let activated = false;
    let retried = false;
    let timer = null;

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
      if (!image.naturalWidth || !image.naturalHeight) {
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
      if (!activated || image.naturalWidth > 0) return;
      timer = setTimeout(
        retryOrFallback, retried ? RETRY_TIMEOUT_MS : INITIAL_TIMEOUT_MS
      );
    };
    const retryOrFallback = () => {
      clearWatch();
      if (image.naturalWidth > 0) {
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
    if (image.complete && image.naturalWidth > 0) {
      assessResolution();
    } else if (image.complete && image.loading !== "lazy") {
      showFallback();
    }

    // Some mobile browser/CDN combinations do not immediately start native
    // lazy requests after scrolling. Activate only when the card approaches
    // the viewport. Observe the container so a fallback can still recover.
    if (typeof IntersectionObserver === "function" && !image.naturalWidth) {
      const observer = new IntersectionObserver((entries) => {
        if (!entries.some(entry => entry.isIntersecting)) return;
        observer.unobserve(container);
        activated = true;
        if (image.naturalWidth > 0) {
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
