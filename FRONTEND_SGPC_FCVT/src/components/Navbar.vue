<!-- ============================================================
 SGPC-FCVT — NAVBAR INSTITUCIONAL (Versión Premium 2025 Sincronizada)
============================================================ -->
<template>
  <nav class="navbar" :class="{ loaded: loaded }">
    <div class="navbar-container">

      <!-- ======================================================
            LOGO INSTITUCIONAL + NOMBRE APP
      ====================================================== -->
      <div class="logo-app-container" @click="$router.push('/')">
        <img
          src="../assets/LOGO-ULEAM-VERTICAL.png"
          alt="Logo ULEAM"
          class="logo-uleam"
        />
        <h1 class="navbar-logo">
          <span class="logo-highlight">SGPC</span> FCVT
        </h1>
      </div>

      <!-- ======================================================
           BARRA DE BÚSQUEDA (SINCRONIZADA)
      ====================================================== -->
      <div class="navbar-search">
        <span class="search-icon">🔍</span>

        <input
          type="text"
          v-model="queryLocal"
          placeholder="Buscar usuarios, proyectos, publicaciones, autores..."
          @focus="expandSearch"
          @blur="collapseSearch"
          @input="buscar"
          @keyup.enter="verTodosResultados"
          ref="searchInput"
        />

        <!-- DROPDOWN RESULTADOS -->
        <div v-if="mostrarResultados" class="search-dropdown">

          <!-- Usuarios -->
          <div v-if="resultados.usuarios.length">
            <h4 class="section-title">Usuarios</h4>
            <ul>
              <li
                v-for="u in resultados.usuarios"
                :key="u.id"
                @click="irAlDetalle(u,'usuario')"
                class="item-row"
              >
                <img v-if="u.avatar_url" :src="u.avatar_url" class="avatar-mini" />
                <div class="item-info">
                  <span class="titulo">{{ u.nombres }} {{ u.apellidos }}</span>
                  <small>{{ u.email }}</small>
                </div>
              </li>
            </ul>
          </div>

          <!-- Proyectos -->
          <div v-if="resultados.proyectos.length">
            <h4 class="section-title">Proyectos</h4>
            <ul>
              <li
                v-for="p in resultados.proyectos"
                :key="p.id"
                @click="irAlDetalle(p,'proyecto')"
                class="item-row"
              >
                <span class="titulo">{{ p.nombre }}</span>
                <small>{{ p.facultad }} — {{ p.carrera }}</small>
              </li>
            </ul>
          </div>

          <!-- Publicaciones -->
          <div v-if="resultados.publicaciones.length">
            <h4 class="section-title">Publicaciones</h4>
            <ul>
              <li
                v-for="pub in resultados.publicaciones"
                :key="pub.id"
                @click="irAlDetalle(pub,'publicacion')"
                class="item-row"
              >
                <span class="titulo">{{ pub.tipo }} — {{ pub.proyecto }}</span>
                <small>{{ pub.autor }} • {{ pub.fecha_publicacion }}</small>
              </li>
            </ul>
          </div>

          <!-- Autores -->
          <div v-if="resultados.autores.length">
            <h4 class="section-title">Autores</h4>
            <ul>
              <li
                v-for="a in resultados.autores"
                :key="a.id"
                @click="irAlDetalle(a,'autor')"
                class="item-row"
              >
                <span class="titulo">{{ a.nombre_completo }}</span>
                <small>{{ a.correo }}</small>
              </li>
            </ul>
          </div>

          <p v-if="!resultadosEncontrados" class="no-resultados">
            No se encontraron coincidencias.
          </p>
        </div>
      </div>

      <!-- ======================================================
           MENÚ USUARIO
      ====================================================== -->
      <div class="navbar-links">

        <!-- No autenticado -->
        <template v-if="!isAuthenticated">
          <button @click="$router.push('/login')" class="btn-link">Iniciar Sesión</button>
          <button @click="$router.push('/register')" class="btn-register">Registro</button>
        </template>

        <!-- Autenticado -->
        <template v-else>
          <div class="user-menu" @click="toggleMenu">

            <img
              v-if="userAvatar"
              :src="userAvatar"
              class="avatar-img"
              alt="avatar"
            />

            <div v-else class="avatar-circle">
              {{ userInitial }}
            </div>

            <span class="welcome">{{ userName }}</span>

            <svg class="arrow" :class="{ open: menuOpen }" width="18" height="18">
              <path fill="currentColor" d="M7 10l5 5 5-5H7z"></path>
            </svg>

            <transition name="fade">
              <div v-if="menuOpen" class="dropdown">
                <button @click="goProfile">Perfil</button>
                <button @click="logout">Cerrar sesión</button>
              </div>
            </transition>

          </div>
        </template>

      </div>

    </div>
  </nav>
</template>

<script setup>
import { computed, ref, onMounted } from "vue";
import { useRouter, useRoute } from "vue-router";
import api from "../api/axios";

import { useUserStore } from "../stores/userStore";
import { useSearchStore } from "../stores/searchStore";

const userStore = useUserStore();
const searchStore = useSearchStore();

const router = useRouter();
const route = useRoute();

const menuOpen = ref(false);
const loaded = ref(false);
const searchInput = ref(null);

/* =======================================
      AUTENTICACIÓN
======================================= */
const isAuthenticated = computed(() => !!localStorage.getItem("access_token"));
const userName = computed(() => userStore.fullName || "Usuario");
const userAvatar = computed(() => userStore.avatarUrl || null);
const userInitial = computed(() => userStore.inicial || "U");

/* =======================================
      CARGAR PERFIL
======================================= */
onMounted(async () => {
  setTimeout(() => (loaded.value = true), 100);

  const token = localStorage.getItem("access_token");
  if (!token) return;

  try {
    const { data } = await api.get("auth/profile/");
    userStore.setUserData(data);
    if (data.avatar_url) userStore.setAvatar(data.avatar_url);
  } catch (err) {
    console.error("Error cargando perfil:", err);
  }
});

/* =======================================
      MENÚ USUARIO
======================================= */
const toggleMenu = () => (menuOpen.value = !menuOpen.value);

const logout = () => {
  userStore.clearUser();
  router.push("/login");
};

const goProfile = () => router.push("/profile");

/* =======================================
      BÚSQUEDA (SINCRONIZADA)
======================================= */
const queryLocal = ref(""); // input interno del navbar
const mostrarResultados = ref(false);

const resultados = ref({
  usuarios: [],
  proyectos: [],
  publicaciones: [],
  autores: []
});

let timeout = null;

const expandSearch = () => {
  searchInput.value.style.width = "520px";
};

const collapseSearch = () => {
  searchInput.value.style.width = "450px";
};

const buscar = () => {
  clearTimeout(timeout);

  if (queryLocal.value.trim().length < 2) {
    mostrarResultados.value = false;
    resultados.value = { usuarios: [], proyectos: [], publicaciones: [], autores: [] };
    return;
  }

  timeout = setTimeout(async () => {
    try {
      const { data } = await api.get(`/busqueda/?q=${queryLocal.value}`);

      resultados.value = data;
      mostrarResultados.value = true;

      // 🔥 SINCRONIZA búsqueda global
      searchStore.setQuery(queryLocal.value);
      searchStore.setResultados(data);

    } catch (err) {
      console.error("Error búsqueda navbar:", err);
    }
  }, 350);
};

const resultadosEncontrados = computed(() =>
  resultados.value.usuarios.length ||
  resultados.value.proyectos.length ||
  resultados.value.publicaciones.length ||
  resultados.value.autores.length
);

/* =======================================
      CLICK EN RESULTADO
======================================= */
const irAlDetalle = (item, tipo) => {
  let q = "";

  if (tipo === "usuario") q = `${item.nombres} ${item.apellidos}`;
  if (tipo === "autor") q = item.nombre_completo;
  if (tipo === "proyecto") q = item.nombre;
  if (tipo === "publicacion") q = item.tipo;

  mostrarResultados.value = false;
  clearTimeout(timeout);

  // sincronizar store
  searchStore.setQuery(q);

  queryLocal.value = "";

  if (route.path === "/resultados-busqueda") {
    router.replace({ path: "/resultados-busqueda", query: { q } });
  } else {
    router.push({ path: "/resultados-busqueda", query: { q } });
  }
};

/* =======================================
      ENTER → VER TODOS LOS RESULTADOS
======================================= */
const verTodosResultados = () => {
  mostrarResultados.value = false;
  clearTimeout(timeout);

  const q = queryLocal.value;

  searchStore.setQuery(q);

  queryLocal.value = "";

  if (route.path === "/resultados-busqueda") {
    router.replace({ path: "/resultados-busqueda", query: { q } });
  } else {
    router.push({ path: "/resultados-busqueda", query: { q } });
  }
};
</script>



<!-- ============================================================
                     ESTILOS PREMIUM
============================================================ -->
<style scoped>
/* NAVBAR */
.navbar {
  position: sticky;
  top: 0;
  width: 100%;
  z-index: 200;

  /* Glass + degradado institucional */
  background: linear-gradient(
    135deg,
    rgba(255,255,255,0.80),
    rgba(240,245,255,0.60)
  );
  backdrop-filter: blur(12px) saturate(180%);

  border-bottom: 1px solid rgba(255,255,255,0.25);
  box-shadow: 0 6px 26px rgba(0,0,0,0.08);

  opacity: 0;
  transform: translateY(-20px);
  transition: all 0.55s ease;
}

.navbar.loaded {
  opacity: 1;
  transform: translateY(0);
}

.navbar-container {
  max-width: 1320px;
  margin: auto;
  padding: 0.65rem 1.5rem;
  display: flex;
  align-items: center;
  justify-content: space-between;
}

/* LOGO */
.logo-app-container {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 4px;
  cursor: pointer;
  transition: 0.25s ease;
}

.logo-app-container:hover {
  transform: scale(1.05);
}

.logo-uleam {
  width: 48px;
  object-fit: contain;
}

.navbar-logo {
  font-size: 0.9rem;
  font-weight: 700;
  letter-spacing: 0.5px;
  color: #1e293b;
}

.logo-highlight {
  color: #2563eb;
}

/* BUSCADOR */
.navbar-search {
  position: relative;
  width: 450px;
}

.navbar-search input {
  width: 450px;
  padding: 13px 16px 13px 42px;
  border-radius: 22px;
  background: rgba(255,255,255,0.92);
  border: 1px solid rgba(200,207,224,0.7);
  font-size: 1rem;
  transition: all 0.25s ease;
}

.search-icon {
  position: absolute;
  top: 50%;
  left: 14px;
  font-size: 1.1rem;
  color: #475569;
  transform: translateY(-50%);
}

.navbar-search input:focus {
  outline: none;
  border-color: #2563eb;
  box-shadow: 0 0 0 4px rgba(37,99,235,0.18);
}

/* DROPDOWN RESULTADOS */
.search-dropdown {
  position: absolute;
  top: 110%;
  width: 100%;
  background: rgba(255,255,255,0.98);
  backdrop-filter: blur(10px);
  border-radius: 14px;
  padding: 12px;
  box-shadow: 0 12px 28px rgba(0,0,0,0.14);
  border: 1px solid rgba(226,232,240,0.9);
  animation: fadeIn 0.25s ease;
}

.section-title {
  margin: 8px 0;
  color: #475569;
  font-weight: 600;
  font-size: 0.8rem;
}

.item-row {
  display: flex;
  align-items: center;
  padding: 9px 6px;
  border-radius: 10px;
  cursor: pointer;
  transition: 0.2s ease;
}

.item-row:hover {
  background: #f1f5f9;
}

.avatar-mini {
  width: 36px;
  height: 36px;
  border-radius: 50%;
  object-fit: cover;
  border: 2px solid #e2e8f0;
}

.item-info .titulo {
  font-weight: 600;
  font-size: 0.92rem;
  color: #1e293b;
}

.no-resultados {
  text-align: center;
  padding: 10px;
  color: #64748b;
}

/* MENU USUARIO */
.user-menu {
  display: flex;
  align-items: center;
  gap: 10px;
  cursor: pointer;
  position: relative;
}

.avatar-img {
  width: 44px;
  height: 44px;
  border-radius: 50%;
  object-fit: cover;

  /* borde institucional + sombra */
  border: 2px solid #2563eb;
  box-shadow: 0 3px 10px rgba(37,99,235,0.25);
}

.avatar-circle {
  width: 44px;
  height: 44px;
  border-radius: 50%;
  display: grid;
  place-items: center;
  font-size: 1rem;
  font-weight: 700;
  color: white;
  background: linear-gradient(135deg, #2563eb, #1e40af);
}

.welcome {
  font-weight: 600;
  color: #334155;
}

.arrow {
  transition: 0.2s ease;
}
.arrow.open {
  transform: rotate(180deg);
}

/* DROPDOWN USUARIO */
.dropdown {
  position: absolute;
  top: 120%;
  right: 0;

  background: rgba(255,255,255,0.94);
  backdrop-filter: blur(12px);

  min-width: 180px;
  border-radius: 14px;
  overflow: hidden;

  border: 1px solid rgba(226,232,240,0.9);
  box-shadow: 0 12px 28px rgba(0,0,0,0.15);

  animation: fadeIn 0.2s ease;
}

.dropdown button {
  padding: 0.9rem 1rem;
  width: 100%;
  border: none;
  background: transparent;
  text-align: left;
  transition: 0.25s;
  font-size: 0.95rem;
  color: #334155;
}

.dropdown button:hover {
  background: rgba(241,245,249,0.95);
  color: #1e40af;
}

/* RESPONSIVE */
@media (max-width: 950px) {
  .navbar-search input,
  .navbar-search {
    width: 100% !important;
  }
}

@keyframes fadeIn {
  from { opacity: 0; transform: translateY(4px); }
  to   { opacity: 1; transform: translateY(0); }
}
</style>
