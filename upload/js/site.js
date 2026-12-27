// Site behaviour: mobile nav, lightbox, and the light client-side filters
// on the species and field-notes index pages. No build step, no deps.
(function () {
  "use strict";

  function ready(fn) {
    if (document.readyState !== "loading") fn();
    else document.addEventListener("DOMContentLoaded", fn);
  }

  // — dark mode toggle —
  function initThemeToggle() {
    var btn = document.getElementById("theme-toggle");
    if (!btn) return;
    var FLICKER_MS = 520;
    var flickering = false;

    function sync() {
      var isDark = document.documentElement.getAttribute("data-theme") === "dark";
      btn.setAttribute("aria-pressed", String(isDark));
      btn.setAttribute("aria-label", isDark ? "Turn the light on" : "Turn the light off");
    }
    sync();

    btn.addEventListener("click", function () {
      if (flickering) return;
      flickering = true;

      var isDark = document.documentElement.getAttribute("data-theme") === "dark";
      if (isDark) {
        document.documentElement.removeAttribute("data-theme");
        try { localStorage.removeItem("theme"); } catch (e) {}
      } else {
        document.documentElement.setAttribute("data-theme", "dark");
        try { localStorage.setItem("theme", "dark"); } catch (e) {}
      }
      sync();

      btn.classList.add("is-flickering");
      setTimeout(function () {
        btn.classList.remove("is-flickering");
        flickering = false;
      }, FLICKER_MS);
    });
  }

  // — homepage gallery: masonry columns, filled in reading order —
  function initGallery() {
    var gallery = document.querySelector(".gallery");
    if (!gallery) return;
    var figures = Array.prototype.slice.call(gallery.querySelectorAll("figure"));
    if (!figures.length) return;
    var built = 0;

    function columnCount() {
      return parseInt(getComputedStyle(gallery).getPropertyValue("--cols"), 10) || 1;
    }

    // Relative height a photo will take up, from the width/height attributes
    // the build writes on every <img>. Columns are equal width, so height is
    // proportional to 1/aspect-ratio -- no need to wait for images to load.
    function unitHeight(fig) {
      var img = fig.querySelector("img");
      var w = img && parseFloat(img.getAttribute("width"));
      var h = img && parseFloat(img.getAttribute("height"));
      return w && h ? h / w : 0.7;
    }

    function layout() {
      var n = columnCount();
      if (n === built) return;   // only rebuild when the breakpoint actually changes
      built = n;
      gallery.textContent = "";
      var cols = [], heights = [];
      for (var i = 0; i < n; i++) {
        var col = document.createElement("div");
        col.className = "gallery-col";
        gallery.appendChild(col);
        cols.push(col);
        heights.push(0);
      }
      var pinned = parseInt(gallery.getAttribute("data-pinned"), 10) || 0;
      // Four columns and every photo says which one it wants (data-col): do
      // exactly that. Anything else -- tablets, phones -- fills by height below.
      var useSlots = n === 4 && figures.every(function (f) { return f.hasAttribute("data-col"); });

      figures.forEach(function (fig, i) {
        var target;
        if (useSlots) {
          target = parseInt(fig.getAttribute("data-col"), 10) - 1;
        } else if (i < pinned) {
          // Pinned photos go round-robin, so photo 1 is top-left, photo 2 is
          // beside it, and the pinned order really is the visual order.
          target = i % n;
        } else {
          // The rest fill in wherever there's least height, which evens up
          // where the columns finish.
          target = heights.indexOf(Math.min.apply(null, heights));
        }
        cols[target].appendChild(fig);
        heights[target] += unitHeight(fig);
      });
    }

    layout();
    window.addEventListener("resize", layout);
  }

  // — camera focus brackets, shown while a big photo loads —
  // They hunt in and out like a camera looking for focus, then snap in, flip
  // colour and fade once the photo is there. The CSS holds them back for a
  // moment, so a photo that loads quickly never flashes them: see .focus in site.css.
  var FOCUS_DELAY = 350;   // keep in step with the delay in site.css
  function addFocus(photo) {
    var el = document.createElement("span");
    el.className = "focus";
    el.setAttribute("aria-hidden", "true");
    el.innerHTML = '<svg viewBox="0 0 96 66" fill="none" stroke="currentColor" stroke-width="2.5">' +
      '<path d="M4 19V4H19M77 4H92V19M92 47V62H77M19 62H4V47"/></svg>';
    photo.appendChild(el);
  }
  function seek(photo, why) {
    if (photo.classList.contains(why)) return;
    photo.classList.remove("is-locked");
    photo.classList.add(why);
    photo.seekStart = Date.now();
  }
  // got = the photo arrived (not a failure, and not you moving on)
  function settle(photo, why, got) {
    if (!photo.classList.contains(why)) return;
    photo.classList.remove(why);
    if (!got || Date.now() - photo.seekStart < FOCUS_DELAY + 100) return;
    photo.classList.add("is-locked");
    clearTimeout(photo.lockTimer);
    photo.lockTimer = setTimeout(function () { photo.classList.remove("is-locked"); }, 700);
  }

  // — small photos (homepage, Species page): a soft version, written into the
  //   page itself, shows until the photo is in, then the photo fades in over it —
  function initSoft() {
    Array.prototype.forEach.call(document.querySelectorAll(".soft + img"), function (img) {
      if (img.complete && img.naturalWidth) return;
      var photo = img.parentNode;
      function done() { photo.classList.remove("is-soft"); }
      photo.classList.add("is-soft");
      img.addEventListener("load", done);
      img.addEventListener("error", done);
    });
  }

  // — species page: focus brackets in the big photo's place until it arrives —
  function initHeroLoading() {
    var hero = document.querySelector(".sp-hero .photo-link img");
    if (!hero) return;
    var photo = hero.parentNode;
    addFocus(photo);
    function done(e) { photo.classList.remove("is-first"); settle(photo, "is-waiting", e.type === "load"); }
    hero.addEventListener("load", done);
    hero.addEventListener("error", done);
    if (!hero.complete) { photo.classList.add("is-first"); seek(photo, "is-waiting"); }
  }

  // — species page: thumbnail strip swaps the big photo —
  function initSpeciesStrip() {
    var strip = document.querySelector(".sp-strip");
    if (!strip) return;
    var hero = document.querySelector(".sp-hero .photo-link img");
    if (!hero) return;
    var thumbs = Array.prototype.slice.call(strip.querySelectorAll(".sp-thumb"));
    var tagEl = document.querySelector(".sp-hero .sp-tag");

    // Scroll the strip sideways (never the page) just far enough to show it.
    function reveal(thumb) {
      var s = strip.getBoundingClientRect(), t = thumb.getBoundingClientRect();
      if (t.left < s.left) strip.scrollLeft -= s.left - t.left + 8;
      else if (t.right > s.right) strip.scrollLeft += t.right - s.right + 8;
    }

    thumbs.forEach(function (thumb) {
      thumb.addEventListener("click", function () {
        thumbs.forEach(function (t) {
          var on = t === thumb;
          t.classList.toggle("is-active", on);
          t.setAttribute("aria-pressed", String(on));
        });
        hero.src = thumb.getAttribute("data-img");
        hero.width = thumb.getAttribute("data-w");
        hero.height = thumb.getAttribute("data-h");
        hero.alt = thumb.getAttribute("data-name") || "";
        if (hero.complete) settle(hero.parentNode, "is-waiting", true); else seek(hero.parentNode, "is-waiting");
        if (tagEl) {
          tagEl.textContent = thumb.getAttribute("data-tag") || "";
          tagEl.hidden = !tagEl.textContent;
        }
        reveal(thumb);
      });
    });
  }

  // — mobile nav —
  function initNav() {
    var toggle = document.querySelector(".nav-toggle");
    var nav = document.querySelector(".site-nav");
    if (!toggle || !nav) return;
    toggle.addEventListener("click", function () {
      var open = nav.classList.toggle("is-open");
      toggle.setAttribute("aria-expanded", String(open));
    });
  }

  // — lightbox —
  function initLightbox() {
    var box = document.getElementById("lightbox");
    if (!box) return;
    var photoEl = box.querySelector(".photo");
    var imgEl = box.querySelector(".lb-img");
    var nameEl = box.querySelector(".lb-name");
    var whenEl = box.querySelector(".lb-when");
    var linkEl = box.querySelector(".lb-link");
    var closeBtn = box.querySelector(".lightbox-close");
    addFocus(photoEl);
    var prevBtn = box.querySelector(".lightbox-prev");
    var nextBtn = box.querySelector(".lightbox-next");

    // A photo is in a group either because it opens the lightbox when clicked
    // (data-lightbox) or because it's only a member that something else opens
    // (data-lightbox-item -- the species page's thumbnails, which swap the big
    // photo rather than opening anything).
    var groups = {};
    document.querySelectorAll("[data-lightbox], [data-lightbox-item]").forEach(function (el) {
      var group = el.getAttribute("data-lightbox") || el.getAttribute("data-lightbox-item") || "default";
      (groups[group] = groups[group] || []).push(el);
    });

    var current = null;
    var index = 0;
    var lastFocused = null;

    function show(group, i) {
      var items = groups[group];
      if (!items || !items.length) return;
      unzoom();
      index = (i + items.length) % items.length;
      current = group;
      var el = items[index];
      // Paging through on a species page: keep the big photo behind the
      // lightbox in step, so closing it lands on the photo you were last on.
      if (el.classList.contains("sp-thumb") && !el.classList.contains("is-active")) el.click();
      var img = el.getAttribute("data-img");
      if (img) {
        photoEl.classList.add("has-photo");
        photoEl.removeAttribute("data-label");
        imgEl.alt = el.getAttribute("data-name") || "";
        load(el, img);
      } else {
        photoEl.classList.remove("has-photo");
        photoEl.setAttribute("data-label", el.getAttribute("data-label") || "");
        imgEl.removeAttribute("src");
      }
      nameEl.textContent = el.getAttribute("data-name") || "";
      whenEl.textContent = [el.getAttribute("data-tag"), el.getAttribute("data-when")].filter(Boolean).join(" \u00b7 ");
      var href = el.getAttribute("data-href");
      if (href) { linkEl.href = href; linkEl.hidden = false; }
      else { linkEl.hidden = true; }
      box.classList.add("is-open");
      box.setAttribute("aria-hidden", "false");
      closeBtn.focus();
    }

    // Opening a photo without a jump: size the frame for the photo straight
    // away (from data-w/data-h), show the small copy already loaded on the page
    // in it, and swap in the full photo once it has arrived. Before this, the
    // frame opened empty or showed the previous photo, then jumped.
    var loadToken = 0;
    var full = null;   // the full-size copy of the photo showing: {url, width, state}
    var size = null;
    function fit() {
      if (!size) return;
      var cs = getComputedStyle(box);
      // less 2px for the photo box's 1px border
      var maxW = Math.min(920, window.innerWidth - parseFloat(cs.paddingLeft) - parseFloat(cs.paddingRight)) - 2;
      var maxH = Math.min(window.innerHeight * 0.64, 620);
      var s = Math.min(maxW / size[0], maxH / size[1], 1);
      imgEl.style.width = Math.round(size[0] * s) + "px";
      imgEl.style.height = Math.round(size[1] * s) + "px";
    }
    // The full-size copy is big, so it is only fetched once you stay on a photo
    // (desktop) or start to zoom, and it takes over from the normal photo when
    // it has fully arrived -- the same picture in the same spot, just sharper.
    function sharpen(swap) {
      if (!full) return;
      if (swap) full.swap = true;
      // zoomed in before the sharp copy is here: the focus brackets hunt
      if (full.state === "ready") settle(photoEl, "is-sharpening", true);
      else if (full.swap) seek(photoEl, "is-sharpening");
      if (full.state === "ready") { if (full.swap && imgEl.getAttribute("src") !== full.url) imgEl.src = full.url; return; }
      if (full.state) return;
      full.state = "loading";
      var mine = full, my = loadToken;
      mine.pic = new Image();
      mine.pic.src = mine.url;
      var ok = mine.pic.decode ? mine.pic.decode() : new Promise(function (res, rej) { mine.pic.onload = res; mine.pic.onerror = rej; });
      ok.then(function () {
        mine.state = "ready";
        if (my === loadToken && full === mine) sharpen(false);
      }, function () {
        mine.state = "";
        if (full === mine) settle(photoEl, "is-sharpening", false);
      });   // no luck: the normal photo stays
    }
    function load(el, normal) {
      full = el.getAttribute("data-full") ? { url: el.getAttribute("data-full"), width: +el.getAttribute("data-fw"), state: "" } : null;
      var inner = el.querySelector("img");
      var w = +el.getAttribute("data-w"), h = +el.getAttribute("data-h");
      if (!(w && h) && inner) { w = +inner.getAttribute("width"); h = +inner.getAttribute("height"); }
      size = w && h ? [w, h] : null;
      if (size) fit(); else { imgEl.style.width = ""; imgEl.style.height = ""; }
      var my = ++loadToken;
      // Hide whatever photo was in the frame last time, right now: a browser
      // keeps showing the old picture until a new one is ready. Until then the
      // frame is a plain dark block of the right shape.
      blank(true);
      photoEl.classList.remove("is-sharpening", "is-loading");
      seek(photoEl, "is-loading");
      var fullShown = false;
      put(normal, my, function () { return true; }, function () {
        fullShown = true;
        settle(photoEl, "is-loading", imgEl.complete && imgEl.naturalWidth > 0);
        var saving = navigator.connection && navigator.connection.saveData;
        if (canZoom.matches && !saving) setTimeout(function () { if (my === loadToken) sharpen(false); }, 600);
      });
      var preview = inner && inner.complete && inner.naturalWidth ? inner.currentSrc || inner.src : "";
      if (preview && preview.indexOf(normal) === -1) {
        put(preview, my, function () { return !fullShown; });
      }
    }
    function blank(on) {
      imgEl.style.visibility = on ? "hidden" : "";
    }
    // Put a photo in the frame only once it is fully downloaded and decoded, so
    // it never appears half-drawn, broken or late. ok() is checked at that
    // moment (the small preview must not replace a full photo already shown).
    function put(url, my, ok, done) {
      var pic = new Image();
      pic.src = url;
      var ready = pic.decode ? pic.decode() : new Promise(function (res, rej) { pic.onload = res; pic.onerror = rej; });
      function go() {
        if (my !== loadToken || !ok()) return;
        imgEl.onload = function () { if (my === loadToken) blank(false); };
        imgEl.src = url;
        if (imgEl.complete && imgEl.naturalWidth) blank(false);
        if (done) done();
      }
      ready.then(go, go);
    }
    function unload() {
      loadToken++;
      full = null;
      imgEl.removeAttribute("src");
      photoEl.classList.remove("is-loading", "is-sharpening", "is-locked");
      blank(true);
    }
    window.addEventListener("resize", function () { if (box.classList.contains("is-open")) fit(); });

    function close() {
      unzoom();
      unload();     // so the next photo opened never shows this one first
      box.classList.remove("is-open");
      box.setAttribute("aria-hidden", "true");
      current = null;
      // Put the keyboard back where it was, not at the top of the document.
      if (lastFocused && document.contains(lastFocused)) lastFocused.focus();
      lastFocused = null;
    }

    document.querySelectorAll("[data-lightbox]").forEach(function (el) {
      el.addEventListener("click", function (e) {
        e.preventDefault();
        lastFocused = el;
        var group = el.getAttribute("data-lightbox") || "default";
        show(group, groups[group].indexOf(el));
      });
    });

    // The species page's big photo opens the lightbox at whichever photo is showing.
    document.querySelectorAll("[data-lightbox-open]").forEach(function (el) {
      el.addEventListener("click", function (e) {
        e.preventDefault();
        lastFocused = el;
        var group = el.getAttribute("data-lightbox-open");
        var at = 0;
        (groups[group] || []).forEach(function (item, n) {
          if (item.classList.contains("is-active")) at = n;
        });
        show(group, at);
      });
    });

    // Desktop zoom: click the photo to zoom in on that spot, move the mouse to
    // look around, click again to zoom back out. It zooms until one photo pixel
    // is one screen pixel, within 2x to 4x. Phones keep their own pinch-zoom.
    var canZoom = window.matchMedia("(min-width: 641px) and (hover: hover)");
    function aim(e) {
      var r = photoEl.getBoundingClientRect();
      var x = Math.min(100, Math.max(0, (e.clientX - r.left) / r.width * 100));
      var y = Math.min(100, Math.max(0, (e.clientY - r.top) / r.height * 100));
      imgEl.style.transformOrigin = x + "% " + y + "%";
    }
    function unzoom() {
      photoEl.classList.remove("is-zoomed", "is-sharpening");
      imgEl.style.transform = "";
      imgEl.style.transformOrigin = "";
    }
    imgEl.addEventListener("click", function (e) {
      if (!canZoom.matches || !photoEl.classList.contains("has-photo")) return;
      if (photoEl.classList.contains("is-loading")) return;   // wait for the sharp photo
      if (photoEl.classList.contains("is-zoomed")) { unzoom(); return; }
      var pixels = full ? full.width : imgEl.naturalWidth;
      var scale = Math.min(4, Math.max(2, pixels / imgEl.offsetWidth / (window.devicePixelRatio || 1)));
      sharpen(true);
      photoEl.classList.add("is-zoomed");
      aim(e);
      imgEl.style.transform = "scale(" + scale + ")";
    });
    // Phones: two fingers down means a pinch-zoom is starting.
    imgEl.addEventListener("touchstart", function (e) {
      if (e.touches.length > 1 && !photoEl.classList.contains("is-loading")) sharpen(true);
    }, { passive: true });
    imgEl.addEventListener("mousemove", function (e) {
      if (photoEl.classList.contains("is-zoomed")) aim(e);
    });

    closeBtn.addEventListener("click", close);
    box.addEventListener("click", function (e) { if (e.target === box) close(); });
    prevBtn.addEventListener("click", function () { if (current) show(current, index - 1); });
    nextBtn.addEventListener("click", function () { if (current) show(current, index + 1); });
    document.addEventListener("keydown", function (e) {
      if (!box.classList.contains("is-open")) return;
      if (e.key === "Escape") close();
      if (e.key === "ArrowLeft" && current) show(current, index - 1);
      if (e.key === "ArrowRight" && current) show(current, index + 1);
      // Keep Tab inside the open lightbox, so you can't tab off into the
      // page behind it while it's covering the screen.
      if (e.key === "Tab") {
        var focusable = [closeBtn, prevBtn, nextBtn];
        if (!linkEl.hidden) focusable.push(linkEl);
        var at = focusable.indexOf(document.activeElement);
        var next = e.shiftKey ? at - 1 : at + 1;
        if (at === -1 || next < 0 || next >= focusable.length) {
          e.preventDefault();
          focusable[e.shiftKey ? focusable.length - 1 : 0].focus();
        }
      }
    });
  }

  // — field notes filters (year / place) —
  function initNotesFilter() {
    var list = document.querySelector(".notes-list");
    var bar = document.querySelector("[data-notes-filters]");
    if (!list || !bar) return;
    var rows = Array.prototype.slice.call(list.querySelectorAll(".note-row"));
    var state = { year: "all", place: "all" };

    function apply() {
      rows.forEach(function (row) {
        var matchYear = state.year === "all" || row.getAttribute("data-year") === state.year;
        var matchPlace = state.place === "all" || row.getAttribute("data-place") === state.place;
        row.hidden = !(matchYear && matchPlace);
      });
    }

    bar.querySelectorAll(".chip").forEach(function (chip) {
      chip.addEventListener("click", function () {
        var kind = chip.getAttribute("data-kind");
        var value = chip.getAttribute("data-value");
        bar.querySelectorAll('.chip[data-kind="' + kind + '"]').forEach(function (c) {
          c.setAttribute("aria-pressed", "false");
        });
        chip.setAttribute("aria-pressed", "true");
        state[kind] = value;
        apply();
      });
    });
  }

  // — species search —
  function initSpeciesSearch() {
    var input = document.querySelector("[data-species-search]");
    if (!input) return;
    var shelves = Array.prototype.slice.call(document.querySelectorAll(".shelf"));
    input.addEventListener("input", function () {
      var q = input.value.trim().toLowerCase();
      shelves.forEach(function (shelf) {
        // photo tiles and the "not yet photographed" links both count
        var items = Array.prototype.slice.call(shelf.querySelectorAll(".shelf-item, .np-item"));
        var any = false;
        items.forEach(function (item) {
          var name = (item.getAttribute("data-name") || "").toLowerCase();
          var match = !q || name.indexOf(q) !== -1;
          item.hidden = !match;
          if (match) any = true;
        });
        // hide the "Not yet photographed:" label once none of its birds match
        var np = shelf.querySelector(".np");
        if (np) np.hidden = !np.querySelector(".np-item:not([hidden])");
        shelf.hidden = !any;
      });
    });
  }

  // — "New in the last 30 days" —
  // The build writes this number in, but the site is only rebuilt on upload
  // day, so it would go stale. Recount it from the first-sighting dates the
  // page carries, against today's date here.
  function initNewCount() {
    var el = document.querySelector("[data-new-dates]");
    if (!el) return;
    var days = parseInt(el.getAttribute("data-new-days"), 10);
    if (!(days > 0)) return;
    var d = new Date();
    d.setDate(d.getDate() - days);
    var since = d.getFullYear() + "-" + ("0" + (d.getMonth() + 1)).slice(-2) + "-" + ("0" + d.getDate()).slice(-2);
    var dates = (el.getAttribute("data-new-dates") || "").split(",");
    var n = 0;
    for (var i = 0; i < dates.length; i++) if (dates[i] && dates[i] > since) n++;
    el.textContent = n;
  }

  ready(function () {
    initNewCount();
    initGallery();
    initThemeToggle();
    initNav();
    initLightbox();
    initSoft();
    initHeroLoading();
    initSpeciesStrip();
    initNotesFilter();
    initSpeciesSearch();
  });
})();
