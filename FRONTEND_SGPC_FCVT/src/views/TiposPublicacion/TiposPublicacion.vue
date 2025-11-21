<template>
  <div class="tipos-container">
    <Navbar />

    <div class="tipos-content">
      <h2 class="tipos-title">Tipos de Publicación</h2>

      <div class="tipos-grid">
        <div
          v-for="tipo in tipos"
          :key="tipo.label"
          class="tipo-card"
          @click="$router.push(tipo.path)"
        >
          <p>{{ tipo.label }}</p>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
const tipos = [
  { label: "Artículos de Alto Impacto", path: "/articulo/alto-impacto/registrar" },
  { label: "Artículos Regionales", path: "/articulo/regional/registrar" },
  { label: "Ponencias", path: "/ponencia/registrar" },
  { label: "Libros", path: "/libro/registrar" },
  { label: "Capítulos de Libro", path: "/capitulo-libro/registrar" },
];
</script>

<style src="./TiposPublicacion.css"></style>