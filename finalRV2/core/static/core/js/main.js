// main.js

document.addEventListener("DOMContentLoaded", function () {
  // Animate elements with fade-in-up when they enter viewport
  const observer = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add("animate");
          observer.unobserve(entry.target);
        }
      });
    },
    { threshold: 0.12 }
  );

  document.querySelectorAll(".fade-in-up").forEach((el) => {
    observer.observe(el);
  });

  // Apply actual animation when .animate is added
  const style = document.createElement("style");
  style.innerHTML = `
      .fade-in-up.animate {
        opacity: 1 !important;
        transform: translateY(0) !important;
      }
    `;
  document.head.appendChild(style);

  // Chat form loading state
  const chatForm = document.getElementById("chat-form");
  if (chatForm) {
    const sendBtn = document.getElementById("send-btn");
    const textarea = document.getElementById("id_question");
    if (sendBtn && textarea) {
      chatForm.addEventListener("submit", function () {
        // Basic guard: don't show loading if empty
        if (!textarea.value.trim()) return;

        const defaultLabel = sendBtn.querySelector(".btn-label-default");
        const loadingLabel = sendBtn.querySelector(".btn-label-loading");

        if (defaultLabel && loadingLabel) {
          defaultLabel.classList.add("d-none");
          loadingLabel.classList.remove("d-none");
        }
        sendBtn.disabled = true;
      });
    }
  }

  console.log("Enhanced Machines Q&A UI loaded.");
});
