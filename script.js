const startBtn = document.getElementById("startBtn");
const quizDiv = document.getElementById("quiz");
const resultDiv = document.getElementById("result");
let answers = [];

startBtn.addEventListener("click", async () => {
  quizDiv.innerHTML = "";
  resultDiv.innerHTML = "";
  answers = [];

  const res = await fetch("http://127.0.0.1:5000/quiz");
  const questions = await res.json();

  questions.forEach(q => {
    const div = document.createElement("div");
    div.className = "question";
    div.innerHTML = `<h3>${q.question}</h3>`;
    q.options.forEach(opt => {
      const btn = document.createElement("button");
      btn.className = "option-btn";
      btn.textContent = opt;
      btn.onclick = () => {
        answers.push(opt);
        if (answers.length === questions.length) {
          getResult();
        }
      };
      div.appendChild(btn);
    });
    quizDiv.appendChild(div);
  });
});

async function getResult() {
  const res = await fetch("http://127.0.0.1:5000/result", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ answers })
  });
  const data = await res.json();
  quizDiv.innerHTML = "";
  resultDiv.innerHTML = `<h2>${data.result}</h2>`;
}
