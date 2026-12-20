import { test } from "node:test";
import assert from "node:assert/strict";
import { validarAnimal, ordenarAnimais, filtrarAnimais, proximoId } from "../public/utils.js";

test("validarAnimal aceita e apara espaços", () => {
  assert.deepEqual(validarAnimal("  Rex ", " Cachorro"), { ok: true, nome: "Rex", especie: "Cachorro" });
});
test("validarAnimal recusa vazio", () => {
  assert.equal(validarAnimal("", "Gato").ok, false);
  assert.equal(validarAnimal("   ", "Gato").ok, false);
  assert.equal(validarAnimal(null, undefined).ok, false);
});
test("validarAnimal recusa mais de 255 caracteres", () => {
  assert.equal(validarAnimal("x".repeat(256), "Gato").ok, false);
  assert.equal(validarAnimal("x".repeat(255), "Gato").ok, true);
});
test("ordenarAnimais por nome sem mutar o original", () => {
  const a = [{ id: 2, nome: "Zeca", especie: "Gato" }, { id: 1, nome: "Ana", especie: "Cão" }];
  assert.deepEqual(ordenarAnimais(a).map((x) => x.nome), ["Ana", "Zeca"]);
  assert.equal(a[0].nome, "Zeca");
});
test("filtrarAnimais por nome ou espécie, sem caixa", () => {
  const a = [{ id: 1, nome: "Rex", especie: "Cachorro" }, { id: 2, nome: "Miau", especie: "Gato" }];
  assert.deepEqual(filtrarAnimais(a, "gato").map((x) => x.id), [2]);
  assert.deepEqual(filtrarAnimais(a, "REX").map((x) => x.id), [1]);
  assert.equal(filtrarAnimais(a, "").length, 2);
});
test("proximoId", () => {
  assert.equal(proximoId([]), 1);
  assert.equal(proximoId([{ id: 3 }, { id: 7 }]), 8);
});
