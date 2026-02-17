// tender_ui/static/tender_ui/js/tender.js
document.addEventListener("DOMContentLoaded", function () {
  const form = document.querySelector("#tender-form");
  if (!form) return;

  form.addEventListener("submit", async function (e) {
    e.preventDefault();
    const data = Object.fromEntries(new FormData(form));
    const response = await fetch("/crm/user-megaprojects/", {
      method: "POST",
      headers: {
        Authorization: `Token ${API_TOKEN}`,
        "Content-Type": "application/json",
      },
      body: JSON.stringify(data),
    });

    if (response.ok) {
      alert("Tender created!");
      window.location.href = "/";
    } else {
      const error = await response.json();
      console.error(error);
      alert("Failed to create tender.");
    }
  });
});
