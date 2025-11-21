<!-- ============================================================
 SGPC-FCVT - Perfil de Usuario Institucional (2025)
 Previsualización grande + Confirmación en modal
============================================================= -->
<template>
  <div class="perfil-container">
    <Navbar />

    <!-- LOADING -->
    <div v-if="loading" class="perfil-loading">
      Cargando perfil...
    </div>

    <!-- PERFIL COMPLETO -->
    <div v-else-if="user" class="perfil-layout">

      <!-- =============================
           COLUMNA IZQUIERDA - FOTO
      ============================== -->
      <aside class="perfil-sidebar">

        <!-- FOTO ACTUAL (sin mostrar preview aquí) -->
        <img
          v-if="user.avatar_url"
          :src="user.avatar_url"
          alt="Foto de perfil"
          class="perfil-avatar"
          @click="openModal(user.avatar_url)"
        />

        <!-- PLACEHOLDER -->
        <div v-else class="perfil-avatar-placeholder">
          {{ user.nombres?.[0] }}{{ user.apellidos?.[0] }}
        </div>

        <!-- BOTÓN CAMBIAR FOTO -->
        <button class="btn-cambiar-foto" @click="openFilePicker">
          Cambiar foto
        </button>

        <!-- INPUT OCULTO -->
        <input
          ref="fileInput"
          type="file"
          accept="image/*"
          style="display: none"
          @change="handleImageSelected"
        />

        <!-- NOMBRE -->
        <h2 class="perfil-nombre">{{ user.nombres }} {{ user.apellidos }}</h2>
        <p class="perfil-rol">{{ user.rol }}</p>
      </aside>

      <!-- =============================
           COLUMNA DERECHA - INFORMACIÓN
      ============================== -->
      <main class="perfil-main">

        <!-- DATOS PERSONALES -->
        <section class="perfil-seccion">
          <h3 class="seccion-titulo">Datos Personales</h3>
          <div class="perfil-info">
            <p><strong>Correo institucional:</strong> {{ user.email }}</p>
            <p><strong>Identificación:</strong> {{ user.identificacion || "N/A" }}</p>
            <p><strong>Fecha de registro:</strong> {{ formatFecha(user.fecha_registro) }}</p>
          </div>
        </section>

        <!-- DATOS ACADÉMICOS -->
        <section class="perfil-seccion">
          <h3 class="seccion-titulo">Información Académica</h3>
          <div class="perfil-info">
            <p><strong>Facultad:</strong> {{ user.facultad || "No asignada" }}</p>
            <p><strong>Carrera:</strong> {{ user.carrera || "No asignada" }}</p>
          </div>
        </section>

        <!-- ACCIONES -->
        <section class="perfil-seccion acciones">
          <h3 class="seccion-titulo">Acciones</h3>
          <div class="perfil-actions">
            <button class="btn-ver-publicaciones" @click="irAMisPublicaciones">
              Ver Proyectos y Publicaciones
            </button>
            <button class="btn-logout" @click="cerrarSesion">
              Cerrar Sesión
            </button>
          </div>
        </section>

      </main>
    </div>

    <!-- ERROR -->
    <div v-else class="perfil-error">
      No se pudo cargar el perfil. Por favor, inicia sesión.
    </div>

    <!-- ============================================================
         MODAL PARA PREVISUALIZACIÓN + CONFIRMAR / CANCELAR
    ============================================================= -->
    <div v-if="showModal" class="modal-overlay">

      <div class="modal-content">
        <!-- FOTO EN GRANDE -->
        <img
          :src="modalImage"
          class="modal-image-circle"
        />

        <!-- BOTONES DEL MODAL -->
        <div class="modal-actions">
          <button
            v-if="isPreviewMode"
            class="btn-confirmar"
            @click="uploadAvatar"
          >
            Guardar foto
          </button>

          <button
            class="btn-cancelar"
            @click="closeModal"
          >
            Cancelar
          </button>
        </div>
      </div>

    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from "vue";
import { useRouter } from "vue-router";
import api from "../../api/axios";

// 🟦 IMPORTAR STORE GLOBAL
import { useUserStore } from "../../stores/userStore";
const userStore = useUserStore();

const router = useRouter();

const user = ref(null);
const loading = ref(true);

// =============================
// CONTROL DE IMAGEN
// =============================
const fileInput = ref(null);
const previewImage = ref(null);
const tempFile = ref(null);

// Modal
const showModal = ref(false);
const modalImage = ref(null);
const isPreviewMode = ref(false);

// ======= FECHA =======
const formatFecha = (fecha) => {
  if (!fecha) return "N/A";
  return new Date(fecha).toLocaleDateString("es-EC", {
    day: "2-digit",
    month: "long",
    year: "numeric",
  });
};

// ======= SESIÓN =======
const cerrarSesion = () => {
  userStore.clearUser();
  router.replace("/login");
};

// ======= NAVEGACIÓN =======
const irAMisPublicaciones = () => {
  router.push("/mis-publicaciones");
};

// =============================
// CAMBIO DE FOTO
// =============================
const openFilePicker = () => {
  fileInput.value.click();
};

const handleImageSelected = (e) => {
  const file = e.target.files[0];
  if (!file) return;

  tempFile.value = file;
  previewImage.value = URL.createObjectURL(file);

  openModal(previewImage.value, true);
};

// =============================
// SUBIR FOTO
// =============================
const uploadAvatar = async () => {
  if (!tempFile.value) return;

  const formData = new FormData();
  formData.append("avatar", tempFile.value);

  try {
    const resp = await api.patch("auth/profile/avatar/", formData, {
      headers: { "Content-Type": "multipart/form-data" },
    });

    // Actualizar en la vista
    user.value.avatar_url = resp.data.avatar_url;

    // Actualizar global (Navbar, Home)
    userStore.setAvatar(resp.data.avatar_url);

    tempFile.value = null;
    previewImage.value = null;
    closeModal();

  } catch (err) {
    console.error("Error al subir avatar:", err);
  }
};

// =============================
// MODAL
// =============================
const openModal = (img, preview = false) => {
  modalImage.value = img;
  isPreviewMode.value = preview;
  showModal.value = true;
};

const closeModal = () => {
  showModal.value = false;

  if (isPreviewMode.value) {
    previewImage.value = null;
    tempFile.value = null;
    isPreviewMode.value = false;
  }
};

// =============================
// CARGA INICIAL
// =============================
onMounted(async () => {
  const token = localStorage.getItem("access_token");
  if (!token) return router.replace("/login");

  try {
    const r = await api.get("auth/profile/");
    user.value = r.data;

  } catch (err) {
    console.error("Error cargando perfil:", err);
    userStore.clearUser();
    router.replace("/login");

  } finally {
    loading.value = false;
  }
});
</script>

<style src="./ProfileView.css"></style>
