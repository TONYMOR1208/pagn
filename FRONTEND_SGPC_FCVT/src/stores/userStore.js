// src/stores/userStore.js
import { defineStore } from "pinia";

export const useUserStore = defineStore("user", {
  state: () => ({
    nombres: localStorage.getItem("nombres") || "",
    apellidos: localStorage.getItem("apellidos") || "",
    avatar: localStorage.getItem("avatar_url") || null,
    rol: localStorage.getItem("rol") || "",
  }),

  getters: {
    fullName(state) {
      return `${state.nombres} ${state.apellidos}`.trim();
    },

    avatarUrl(state) {
      return state.avatar;
    },

    inicial(state) {
      return state.nombres?.charAt(0)?.toUpperCase() || "U";
    }
  },

  actions: {
    setUserData(data) {
      this.nombres = data.nombres || "";
      this.apellidos = data.apellidos || "";
      this.rol = data.rol || "";

      localStorage.setItem("nombres", this.nombres);
      localStorage.setItem("apellidos", this.apellidos);
      localStorage.setItem("rol", this.rol);
    },

    setAvatar(url) {
      this.avatar = url;
      localStorage.setItem("avatar_url", url);
    },

    clearUser() {
      this.nombres = "";
      this.apellidos = "";
      this.avatar = null;
      this.rol = "";

      localStorage.removeItem("nombres");
      localStorage.removeItem("apellidos");
      localStorage.removeItem("avatar_url");
      localStorage.removeItem("rol");
      localStorage.removeItem("access_token");
      localStorage.removeItem("refresh_token");
    }
  }
});
