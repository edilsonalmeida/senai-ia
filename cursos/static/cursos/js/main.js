// Menu responsivo
const botao = document.querySelector(".menu-btn");
const nav = document.querySelector(".nav");
if (botao && nav) {
  botao.addEventListener("click", () => {
    const aberto = nav.classList.toggle("aberto");
    botao.setAttribute("aria-expanded", aberto);
  });
}
