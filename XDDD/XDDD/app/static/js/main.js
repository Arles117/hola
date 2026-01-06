document.addEventListener("DOMContentLoaded", function() {
  const modo = document.querySelector('select[name="modo"]');
  if (modo) {
    const manualDiv = document.getElementById("manualOptions");
    const handler = () => manualDiv.style.display = modo.value === "manual" ? "block" : "none";
    modo.addEventListener("change", handler);
    handler();
  }
});
