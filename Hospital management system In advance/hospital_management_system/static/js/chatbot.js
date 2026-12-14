/* Shared chatbot helpers. The widget markup owns the chat UI and calls these hooks. */
(function () {
  "use strict";

  window.getChatbotCsrfToken = function () {
    const cookie = document.cookie.split("; ").find(function (item) {
      return item.startsWith("csrftoken=");
    });
    return cookie ? decodeURIComponent(cookie.split("=")[1]) : "";
  };

  window.chatbotRequest = async function (message) {
    const response = await fetch("/chatbot/api/chat/", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        "X-CSRFToken": window.getChatbotCsrfToken(),
      },
      body: JSON.stringify({ message: message }),
    });
    if (!response.ok) {
      throw new Error("Chatbot request failed");
    }
    return response.json();
  };
})();
