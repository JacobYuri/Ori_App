self.addEventListener("install", (event) => {
  console.log("Service Worker: Installed");
});

self.addEventListener("fetch", (event) => {
  // You can add caching here later
});
