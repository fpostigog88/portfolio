(function () {
  'use strict';

  var measurementId = 'G-QNWVGSNNHS';
  if (window.__felipeGa4Initialized) return;
  window.__felipeGa4Initialized = true;

  window.dataLayer = window.dataLayer || [];
  function gtag() {
    window.dataLayer.push(arguments);
  }
  window.gtag = gtag;
  window.gtag('js', new Date());
  window.gtag('config', measurementId, {
    // Keep query-string values out of GA4 while preserving the page path.
    page_location: window.location.origin + window.location.pathname
  });

  var script = document.createElement('script');
  script.async = true;
  script.src = 'https://www.googletagmanager.com/gtag/js?id=' + measurementId;
  document.head.appendChild(script);
})();
