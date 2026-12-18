import { validarAnimal, ordenarAnimais, filtrarAnimais, proximoId } from "./utils.js";

const CHAVE = "cadastropet.animais.v1";
const $ = (id) => document.getElementById(id);
let editandoId = null;

function carregar() {
  try {
    const dados = JSON.parse(localStorage.getItem(CHAVE) || "[]");
    return Array.isArray(dados) ? dados.filter((a) => a && a.nome && a.especie) : [];
  } catch {
    return [];
  }
}
function guardar(animais) {
  localStorage.setItem(CHAVE, JSON.stringify(animais));
}

function render() {
  const animais = ordenarAnimais(filtrarAnimais(carregar(), $("busca").value));
  const total = carregar().length;
  $("contagem").textContent = total ? `(${total})` : "";
  $("vazio").hidden = animais.length > 0;
  $("vazio").textContent = total
    ? "Nenhum animal corresponde à busca."
    : "Nenhum animal cadastrado ainda neste dispositivo.";
  $("tabela").hidden = animais.length === 0;
  const lista = $("lista");
  lista.replaceChildren();
  for (const animal of animais) {
    const tr = document.createElement("tr");
    for (const texto of [`#${animal.id}`, animal.nome, animal.especie]) {
      const td = document.createElement("td");
      td.textContent = texto;
      tr.append(td);
    }
    const tdAcoes = document.createElement("td");
    const btnEditar = document.createElement("button");
    btnEditar.type = "button";
    btnEditar.textContent = "Editar";
    btnEditar.addEventListener("click", () => iniciarEdicao(animal));
    const btnExcluir = document.createElement("button");
    btnExcluir.type = "button";
    btnExcluir.textContent = "Excluir";
    btnExcluir.className = "perigo";
    btnExcluir.addEventListener("click", () => {
      if (!confirm(`Excluir ${animal.nome}?`)) return;
      guardar(carregar().filter((a) => a.id !== animal.id));
      if (editandoId === animal.id) cancelarEdicao();
      render();
    });
    tdAcoes.append(btnEditar, " ", btnExcluir);
    tr.append(tdAcoes);
    lista.append(tr);
  }
}

function iniciarEdicao(animal) {
  editandoId = animal.id;
  $("nome").value = animal.nome;
  $("especie").value = animal.especie;
  $("form-titulo").textContent = `Editar ${animal.nome}`;
  $("guardar").textContent = "Salvar alterações";
  $("cancelar").hidden = false;
  $("nome").focus();
}
function cancelarEdicao() {
  editandoId = null;
  $("form").reset();
  $("form-titulo").textContent = "Cadastrar animal";
  $("guardar").textContent = "Cadastrar";
  $("cancelar").hidden = true;
  $("erro").hidden = true;
}

$("form").addEventListener("submit", (ev) => {
  ev.preventDefault();
  const resultado = validarAnimal($("nome").value, $("especie").value);
  if (!resultado.ok) {
    $("erro").textContent = resultado.erro;
    $("erro").hidden = false;
    return;
  }
  const animais = carregar();
  if (editandoId === null) {
    animais.push({ id: proximoId(animais), nome: resultado.nome, especie: resultado.especie });
  } else {
    const alvo = animais.find((a) => a.id === editandoId);
    if (alvo) { alvo.nome = resultado.nome; alvo.especie = resultado.especie; }
  }
  guardar(animais);
  cancelarEdicao();
  render();
});
$("cancelar").addEventListener("click", cancelarEdicao);
$("busca").addEventListener("input", render);
render();

if ("serviceWorker" in navigator) {
  navigator.serviceWorker.register("sw.js").catch(() => {});
}
