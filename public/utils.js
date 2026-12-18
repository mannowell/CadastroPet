// Lógica pura do CadastroPet (modo estático local), testável sem DOM.
export const MAX_LEN = 255;

export function validarAnimal(nome, especie) {
  const n = String(nome ?? "").trim();
  const e = String(especie ?? "").trim();
  if (!n || !e) return { ok: false, erro: "Nome e espécie são obrigatórios." };
  if (n.length > MAX_LEN || e.length > MAX_LEN)
    return { ok: false, erro: `Nome e espécie têm no máximo ${MAX_LEN} caracteres.` };
  return { ok: true, nome: n, especie: e };
}

export function ordenarAnimais(animais) {
  return [...animais].sort(
    (a, b) => a.nome.localeCompare(b.nome, "pt-BR") || a.id - b.id
  );
}

export function filtrarAnimais(animais, termo) {
  const t = String(termo ?? "").trim().toLowerCase();
  if (!t) return [...animais];
  return animais.filter(
    (a) => a.nome.toLowerCase().includes(t) || a.especie.toLowerCase().includes(t)
  );
}

export function proximoId(animais) {
  return animais.reduce((max, a) => Math.max(max, a.id || 0), 0) + 1;
}
