const form = document.querySelector("#form");
const result = document.querySelector("#result");

const EXAMPLES = {
  normal: { type: "M", air_temperature: 298.1, process_temperature: 308.6,
            rotational_speed: 1551, torque: 42.8, tool_wear: 0 },
  failure: { type: "L", air_temperature: 298.4, process_temperature: 308.2,
             rotational_speed: 1282, torque: 60.7, tool_wear: 216 },
};

function showResult(text, status) {
  result.textContent = text;
  result.className = status;
}

function readForm() {
  const entries = [...new FormData(form)];
  return Object.fromEntries(
    entries.map(([key, value]) => [key, key === "type" ? value : Number(value)]),
  );
}

document.querySelectorAll("[data-example]").forEach((button) => {
  button.addEventListener("click", () => {
    Object.entries(EXAMPLES[button.dataset.example]).forEach(([name, value]) => {
      form.elements[name].value = value;
    });
    showResult("", "");
  });
});

form.addEventListener("input", () => showResult("", ""));

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  try {
    const response = await fetch("/api/predict", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(readForm()),
    });
    const body = await response.json();
    if (!response.ok) {
      showResult(body.error, "error");
      return;
    }
    showResult(body.label, body.prediction === 1 ? "danger" : "ok");
  } catch {
    showResult("Não foi possível falar com o servidor.", "error");
  }
});
