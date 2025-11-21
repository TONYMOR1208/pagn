<template>
  <div class="home-container">
    <Navbar />

    <!-- CARRUSEL -->
    <section class="banner-section" v-if="banners.length">
      <div class="banner-carousel">
        <div
          v-for="(banner, index) in banners"
          :key="banner.id"
          class="banner-slide"
          :class="{ active: index === currentBanner }"
        >
          <img :src="banner.image_url" :alt="banner.title" class="banner-img" />

          <div class="banner-overlay">
            <h2>{{ banner.title || "Facultad de Ciencias de la Vida y Tecnologías" }}</h2>
          </div>
        </div>
      </div>
    </section>

    <!-- Placeholder si no existen banners -->
    <section v-else class="banner-placeholder">
      <p>🔄 Cargando banners institucionales...</p>
    </section>

    <!-- PANEL ADMIN -->
    <div v-if="usuario?.rol === 'administrador'" class="admin-panel-container">
      <button class="btn-admin-banner" @click="panelAbierto = !panelAbierto">
        {{ panelAbierto ? "Cerrar Administración" : "Administrar Banners" }}
      </button>

      <div v-if="panelAbierto" class="admin-panel">
        
        <!-- Subir banner -->
        <div class="panel-section">
          <h3>Subir nuevo banner</h3>

          <input type="file" accept="image/*" @change="onFileChange" />

          <div v-if="preview" class="preview-box">
            <img :src="preview" alt="Vista previa" />
          </div>

          <button 
            class="btn-subir"
            :disabled="!file"
            @click="subirBanner"
          >
            Subir Banner
          </button>
        </div>

        <!-- Lista de banners -->
        <div class="panel-section">
          <h3>Banners registrados</h3>

          <div class="banner-list">
            <div class="banner-item" v-for="b in banners" :key="b.id">
              <img :src="b.image_url" class="banner-mini" />

              <button @click="eliminarBanner(b.id)" class="btn-eliminar">
                Eliminar
              </button>
            </div>

            <p v-if="banners.length === 0" class="texto-vacio">
              No hay banners registrados.
            </p>
          </div>
        </div>

      </div>
    </div>

    <!-- TARJETAS -->
    <main class="dashboard-grid">
      <div class="dashboard-card" @click="goTipos">
        <div class="card-header">
          <h3>Tipos de Publicación</h3>
        </div>
        <p>Acceda a las distintas categorías de publicaciones institucionales.</p>
        <button class="btn-acceder">Ingresar</button>
      </div>
    </main>
  </div>
</template>

<script setup>
import { ref, onMounted } from "vue";
import { useRouter } from "vue-router";
import api from "../../api/axios";


const router = useRouter();

const usuario = ref(null);
const banners = ref([]);
const currentBanner = ref(0);

// ADMIN
const panelAbierto = ref(false);
const file = ref(null);
const preview = ref(null);

onMounted(async () => {
  try {
    const resUser = await api.get("/auth/profile/");
    usuario.value = resUser.data;
  } catch {
    router.replace("/login");
  }
  cargarBanners();
});

// Cargar banners
const cargarBanners = async () => {
  const res = await api.get("/banners/");
  banners.value = res.data;
};

// Preview
const onFileChange = (e) => {
  file.value = e.target.files[0];
  preview.value = file.value ? URL.createObjectURL(file.value) : null;
};

// Subir banner
const subirBanner = async () => {
  const form = new FormData();
  form.append("image", file.value);
  form.append("title", "Banner institucional");

  await api.post("/banners/", form, {
    headers: { "Content-Type": "multipart/form-data" },
  });

  file.value = null;
  preview.value = null;
  cargarBanners();
};

// Eliminar banner
const eliminarBanner = async (id) => {
  if (!confirm("¿Desea eliminar este banner?")) return;
  await api.delete(`/banners/${id}/`);
  cargarBanners();
};

// Carrusel automático
setInterval(() => {
  if (banners.value.length)
    currentBanner.value = (currentBanner.value + 1) % banners.value.length;
}, 5000);

const goTipos = () => router.push("/tipos-publicacion");
</script>

<style src="./HomeView.css"></style>
