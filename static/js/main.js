// copy button
document.addEventListener("click", function (e) {
  if (!e.target) return;
  if (e.target.id === "copyBtn") {
    const a = document.getElementById("shortUrl");
    if (!a) return;
    const url = a.href;
    navigator.clipboard.writeText(url).then(() => {
      e.target.textContent = "Copied ✓";
      setTimeout(() => { e.target.textContent = "📋 Copy"; }, 2000);
    }).catch(() => {
      alert("Could not copy. You can manually select and copy the link.");
    });
  }
});