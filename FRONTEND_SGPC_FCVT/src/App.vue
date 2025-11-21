<template>
  <div id="app">

    <!-- 🔝 NAVBAR -->
    <Navbar v-if="showNavbar" />

    <!-- 🚀 VISTAS -->
    <router-view />

    <!-- 🔻 FOOTER INSTITUCIONAL (solo donde corresponde) -->
    <FooterSGPC v-if="showNavbar" />

  </div>
</template>

<script setup>
import { computed } from "vue";
import { useRoute } from "vue-router";

// Componentes
import Navbar from "./components/Navbar.vue";
import FooterSGPC from "./components/FooterSGPC.vue";

const route = useRoute();

// Oculta NAVBAR y FOOTER en login y registro
const showNavbar = computed(() => !["/login", "/register", "/inicio"].includes(route.path));
</script>

<style>
body {
  margin: 0;
  padding: 0;
  background: #f9fafc;
  font-family: "Poppins", sans-serif;
}
</style>
