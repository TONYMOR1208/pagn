import { defineStore } from "pinia";

export const useSearchStore = defineStore("search", {
  state: () => ({
    query: "",
    resultados: {
      usuarios: [],
      autores: [],
      proyectos: [],
      publicaciones: []
    }
  }),

  actions: {
    setQuery(q) {
      this.query = q;
    },

    setResultados(res) {
      this.resultados = res;
    },

    clearResultados() {
      this.resultados = {
        usuarios: [],
        autores: [],
        proyectos: [],
        publicaciones: []
      };
    }
  }
});
